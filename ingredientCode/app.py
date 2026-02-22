import os
import cv2
import openpyxl
import pytesseract
import numpy as np
import re 
import json
from datetime import datetime
from flask import Flask, render_template, request, jsonify, send_from_directory
from werkzeug.utils import secure_filename
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
import google.generativeai as genai
import base64
from PIL import Image
import io
import sqlite3
import requests
import time
from threading import Lock

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size
app.config['ALLOWED_EXTENSIONS'] = {'png', 'jpg', 'jpeg', 'bmp'}

# Create uploads directory if it doesn't exist
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# Configure Gemini API - IMPORTANT: Replace with your actual API key
# You can get your API key from: https://makersuite.google.com/app/apikey
GEMINI_API_KEY = 'AIzaSyCmR90cZo1yXnhxRWNUsEsQRgNK3X2zNoM'  # Replace this with your actual API key
GEMINI_MODEL_NAME = os.environ.get('GEMINI_MODEL_NAME', 'gemini-2.0-flash-exp')
GEMINI_API_VERSION = os.environ.get('GEMINI_API_VERSION', 'v1beta')  # v1 or v1beta
GEMINI_API_MODEL_PATH = (
    GEMINI_MODEL_NAME if GEMINI_MODEL_NAME.startswith('models/')
    else f"models/{GEMINI_MODEL_NAME}"
)
genai.configure(api_key=GEMINI_API_KEY)
model = genai.GenerativeModel(GEMINI_MODEL_NAME)

def build_gemini_url(api_version: str) -> str:
    return f"https://generativelanguage.googleapis.com/{api_version}/{GEMINI_API_MODEL_PATH}:generateContent?key={GEMINI_API_KEY}"

GEMINI_API_URL = build_gemini_url(GEMINI_API_VERSION)

# Basic rate limiting so we do not exceed Gemini per-second quotas
API_MIN_INTERVAL = float(os.environ.get('GEMINI_MIN_INTERVAL', 3.0))
MAX_API_RETRIES = int(os.environ.get('GEMINI_MAX_RETRIES', 4))
BACKOFF_BASE = float(os.environ.get('GEMINI_BACKOFF_BASE', 2.0))
_api_lock = Lock()
_last_api_call_time = 0.0

# In-memory cache to minimize duplicate calls within the same process
IN_MEMORY_SIDE_EFFECT_CACHE = {}

def wait_for_api_slot():
    """Block until enough time has passed since the previous Gemini call."""
    global _last_api_call_time
    with _api_lock:
        now = time.time()
        wait_time = API_MIN_INTERVAL - (now - _last_api_call_time)
        if wait_time > 0:
            time.sleep(wait_time)
        _last_api_call_time = time.time()

# Path to tesseract.exe - Update this path if Tesseract is installed elsewhere
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

# Load harmful ingredients from the Excel file
wb = openpyxl.load_workbook('harmful_ingredients.xlsx')
sheet = wb.active

# Load pre-trained sentence transformer model
embedding_model = SentenceTransformer('all-MiniLM-L6-v2')

# Precompute embeddings for harmful ingredients
harmful_ingredients_list = [row[0].lower() for row in sheet.iter_rows(min_row=2, values_only=True)]
harmful_embeddings = embedding_model.encode(harmful_ingredients_list, convert_to_tensor=True)

# Initialize SQLite database
def init_db():
    conn = sqlite3.connect('ingredient_history.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS search_history
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  ingredient TEXT,
                  is_safe BOOLEAN,
                  side_effects TEXT,
                  timestamp DATETIME DEFAULT CURRENT_TIMESTAMP)''')
    c.execute('''CREATE TABLE IF NOT EXISTS image_history
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  filename TEXT,
                  result TEXT,
                  unsafe_ingredients TEXT,
                  timestamp DATETIME DEFAULT CURRENT_TIMESTAMP)''')
    conn.commit()
    conn.close()

init_db()

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in app.config['ALLOWED_EXTENSIONS']

def get_ingredient_side_effects(ingredient):
    """Retrieve side effects for a given ingredient using Gemini REST API with caching and rate limiting."""
    ingredient_key = ingredient.strip().lower()
    if not ingredient_key:
        return "No ingredient provided."

    cached = IN_MEMORY_SIDE_EFFECT_CACHE.get(ingredient_key)
    if cached:
        return cached

    prompt = (
        f"Provide a concise summary of potential side effects for the cosmetic ingredient {ingredient} in 2-3 sentences. "
        f"Focus on medical information and negative effects."
    )
    payload = {"contents": [{"parts": [{"text": prompt}]}]}
    headers = {'Content-Type': 'application/json'}

    last_error = None
    for attempt in range(MAX_API_RETRIES):
        try:
            wait_for_api_slot()
            response = requests.post(GEMINI_API_URL, json=payload, headers=headers, timeout=30)
            if response.status_code == 200:
                data = response.json()
                text = data['candidates'][0]['content']['parts'][0]['text'].strip()
                IN_MEMORY_SIDE_EFFECT_CACHE[ingredient_key] = text
                return text
            # If model+version combo is wrong (404), auto-switch v1 <-> v1beta once and retry immediately
            if response.status_code == 404 and attempt < MAX_API_RETRIES - 1:
                alt_version = 'v1' if GEMINI_API_URL.split('/')[3] == 'v1beta' else 'v1beta'
                # rebuild URL with alternate version and try again next loop
                alt_url = build_gemini_url(alt_version)
                GEMINI_ALT_URL = alt_url  # local var for clarity
                time.sleep(0.2)
                response2 = requests.post(GEMINI_ALT_URL, json=payload, headers=headers, timeout=30)
                if response2.status_code == 200:
                    data = response2.json()
                    text = data['candidates'][0]['content']['parts'][0]['text'].strip()
                    IN_MEMORY_SIDE_EFFECT_CACHE[ingredient_key] = text
                    return text
                # if second try also fails, fall through to handle codes
            if response.status_code == 429 and attempt < MAX_API_RETRIES - 1:
                time.sleep(BACKOFF_BASE ** attempt)
                continue
            last_error = f"API returned status {response.status_code}: {response.text[:120]}"
            break
        except Exception as exc:
            last_error = str(exc)
            if attempt < MAX_API_RETRIES - 1:
                time.sleep(BACKOFF_BASE ** attempt)
                continue
            break

    return f"Unable to retrieve information for {ingredient}. Error: {last_error or 'Unknown error'}"


def get_cached_side_effects(ingredient):
    """Return the most recent successful side effect summary for a harmful ingredient, if available."""
    conn = sqlite3.connect('ingredient_history.db')
    c = conn.cursor()
    c.execute(
        '''SELECT side_effects FROM search_history
           WHERE ingredient = ? AND is_safe = 0 AND side_effects NOT LIKE 'Unable%'
           ORDER BY timestamp DESC LIMIT 1''',
        (ingredient,)
    )
    row = c.fetchone()
    conn.close()
    return row[0] if row else None


def save_search_history_entry(ingredient_name, is_safe, side_effects):
    conn = sqlite3.connect('ingredient_history.db')
    c = conn.cursor()
    c.execute('''INSERT INTO search_history (ingredient, is_safe, side_effects)
                 VALUES (?, ?, ?)''',
              (ingredient_name, is_safe, side_effects))
    conn.commit()
    conn.close()


def state_space_search(product_ingredients, threshold=0.8):
    """Explore the state space to find matches for harmful ingredients."""
    unsafe_ingredients = []
    
    # Generate embeddings for product ingredients
    product_embeddings = embedding_model.encode(product_ingredients, convert_to_tensor=True)
    
    # Calculate similarity matrix
    similarity_matrix = cosine_similarity(product_embeddings, harmful_embeddings)
    
    # Traverse the state space
    for i, product_ingredient in enumerate(product_ingredients):
        for j, harmful_ingredient in enumerate(harmful_ingredients_list):
            similarity = similarity_matrix[i][j]
            if similarity >= threshold:
                unsafe_ingredients.append(harmful_ingredient)
                break
    
    return list(set(unsafe_ingredients))

def check_safety(product_text):
    """Check for unsafe ingredients in the OCR-extracted product text."""
    product_ingredients = [ingredient.strip().lower() for ingredient in product_text.split(',')]
    unsafe_ingredients = state_space_search(product_ingredients)
    
    confirmed_unsafe = [
        ingredient for ingredient in unsafe_ingredients
        if any(ingredient in product for product in product_ingredients)
    ]
    
    return confirmed_unsafe

def highlight_ingredients(image, unsafe_ingredients):
    """Highlight harmful ingredients in the image."""
    highlighted_image = image.copy()
    data = pytesseract.image_to_data(image, output_type=pytesseract.Output.DICT)
    
    lines = {}
    for i, word in enumerate(data['text']):
        if word.strip():
            line_num = data['line_num'][i]
            if line_num not in lines:
                lines[line_num] = []
            lines[line_num].append(i)
    
    for ingredient in unsafe_ingredients:
        ingredient_lower = ingredient.lower()
        for line_indices in lines.values():
            line_text = " ".join(data['text'][i] for i in line_indices).lower()
            
            if ingredient_lower in line_text:
                start_idx = line_text.find(ingredient_lower)
                end_idx = start_idx + len(ingredient_lower)
                
                word_positions = []
                current_position = 0
                for i in line_indices:
                    word = data['text'][i]
                    word_length = len(word)
                    if current_position <= start_idx < current_position + word_length or \
                            current_position <= end_idx <= current_position + word_length:
                        word_positions.append(i)
                    current_position += word_length + 1
                
                if word_positions:
                    x_min = min(data['left'][i] for i in word_positions)
                    y_min = min(data['top'][i] for i in word_positions)
                    x_max = max(data['left'][i] + data['width'][i] for i in word_positions)
                    y_max = max(data['top'][i] + data['height'][i] for i in word_positions)
                    
                    overlay = highlighted_image.copy()
                    cv2.rectangle(overlay, (x_min, y_min), (x_max, y_max), (0, 0, 255), -1)
                    cv2.addWeighted(overlay, 0.3, highlighted_image, 0.7, 0, highlighted_image)
                    cv2.rectangle(highlighted_image, (x_min, y_min), (x_max, y_max), (0, 0, 255), 2)
    
    return highlighted_image

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/dashboard')
def dashboard():
    return render_template('dashboard.html')

@app.route('/api/analyze-image', methods=['POST'])
def analyze_image():
    if 'image' not in request.files:
        return jsonify({'error': 'No image file provided'}), 400
    
    file = request.files['image']
    if file.filename == '':
        return jsonify({'error': 'No selected file'}), 400
    
    if file and allowed_file(file.filename):
        filename = secure_filename(file.filename)
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f"{timestamp}_{filename}"
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
        
        # Process image
        image = cv2.imread(filepath)
        product_text = pytesseract.image_to_string(image)
        unsafe_ingredients = check_safety(product_text)
        
        # Get side effects for each unsafe ingredient
        ingredients_details = []
        for ingredient in unsafe_ingredients:
            side_effects = get_cached_side_effects(ingredient) or get_ingredient_side_effects(ingredient)
            # Cache result for future queries
            save_search_history_entry(ingredient, False, side_effects)
            ingredients_details.append({
                'name': ingredient,
                'side_effects': side_effects
            })
        
        # Highlight ingredients in image
        highlighted_image = highlight_ingredients(image, unsafe_ingredients)
        
        # Convert highlighted image to base64
        _, buffer = cv2.imencode('.jpg', highlighted_image)
        highlighted_base64 = base64.b64encode(buffer).decode('utf-8')
        
        # Determine if product is safe
        is_safe = len(unsafe_ingredients) == 0
        result = "SAFE" if is_safe else "UNSAFE"
        
        # Save to database
        conn = sqlite3.connect('ingredient_history.db')
        c = conn.cursor()
        c.execute('''INSERT INTO image_history (filename, result, unsafe_ingredients)
                     VALUES (?, ?, ?)''',
                  (filename, result, json.dumps(unsafe_ingredients)))
        conn.commit()
        conn.close()
        
        return jsonify({
            'success': True,
            'is_safe': is_safe,
            'result': result,
            'unsafe_ingredients': ingredients_details,
            'highlighted_image': highlighted_base64,
            'extracted_text': product_text
        })
    
    return jsonify({'error': 'Invalid file type'}), 400

@app.route('/api/search-ingredient', methods=['POST'])
def search_ingredient():
    data = request.get_json()
    ingredient_name = data.get('ingredient', '').strip().lower()
    
    if not ingredient_name:
        return jsonify({'error': 'No ingredient name provided'}), 400
    
    # Check if ingredient is in harmful list
    is_harmful = ingredient_name in harmful_ingredients_list
    
    # Get side effects (prefer cached results to reduce API calls)
    if is_harmful:
        side_effects = get_cached_side_effects(ingredient_name) or get_ingredient_side_effects(ingredient_name)
    else:
        side_effects = "This ingredient is generally considered safe."
    
    # Save to search history
    save_search_history_entry(ingredient_name, not is_harmful, side_effects)
    
    return jsonify({
        'success': True,
        'ingredient': ingredient_name,
        'is_safe': not is_harmful,
        'side_effects': side_effects
    })

@app.route('/api/search-history', methods=['GET'])
def get_search_history():
    conn = sqlite3.connect('ingredient_history.db')
    c = conn.cursor()
    c.execute('''SELECT ingredient, is_safe, side_effects, timestamp 
                 FROM search_history 
                 ORDER BY timestamp DESC 
                 LIMIT 50''')
    rows = c.fetchall()
    conn.close()
    
    history = []
    for row in rows:
        history.append({
            'ingredient': row[0],
            'is_safe': bool(row[1]),
            'side_effects': row[2],
            'timestamp': row[3]
        })
    
    return jsonify({'success': True, 'history': history})

@app.route('/api/image-history', methods=['GET'])
def get_image_history():
    conn = sqlite3.connect('ingredient_history.db')
    c = conn.cursor()
    c.execute('''SELECT filename, result, unsafe_ingredients, timestamp 
                 FROM image_history 
                 ORDER BY timestamp DESC 
                 LIMIT 50''')
    rows = c.fetchall()
    conn.close()
    
    history = []
    for row in rows:
        history.append({
            'filename': row[0],
            'result': row[1],
            'unsafe_ingredients': json.loads(row[2]),
            'timestamp': row[3]
        })
    
    return jsonify({'success': True, 'history': history})

@app.route('/uploads/<filename>')
def uploaded_file(filename):
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
