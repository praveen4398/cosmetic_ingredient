# Ingredient Inspector - AI-Based Cosmetic Safety Analyzer

A comprehensive web-based application that uses AI and Natural Language Processing to detect unsafe or dangerous ingredients in consumer cosmetic products.

## Features

### 🏠 Homepage
- Modern, responsive landing page
- Feature highlights
- Easy navigation to dashboard

### 📊 Dashboard
- **Image Analysis**: Upload product images to automatically detect and highlight harmful ingredients
- **Ingredient Search**: Search for specific ingredients to check their safety
- **History Tracking**: View past searches and analyzed images
- **Real-time Results**: Instant feedback on product safety

### 🤖 AI-Powered Analysis
- OCR (Optical Character Recognition) for text extraction from images
- Sentence transformers for fuzzy matching of ingredients
- Handles spelling variations and OCR errors
- Google Gemini AI for detailed side effect information

## Installation

### Prerequisites
1. **Python 3.8+**
2. **Tesseract OCR** - Download and install from: https://github.com/UB-Mannheim/tesseract/wiki
   - Default installation path: `C:\Program Files\Tesseract-OCR\tesseract.exe`
3. **Google Gemini API Key** - Get from: https://makersuite.google.com/app/apikey

### Setup Steps

1. **Clone or download the repository**

2. **Install Python dependencies**
```bash
pip install -r requirements.txt
```

3. **Configure API Key**
   - Open `app.py`
   - Replace the API key on line 23:
   ```python
   genai.configure(api_key='YOUR_API_KEY_HERE')
   ```

4. **Ensure harmful_ingredients.xlsx exists**
   - The file should contain a list of harmful ingredients
   - Format: One ingredient per row starting from row 2

5. **Run the application**
```bash
python app.py
```

6. **Access the application**
   - Open your browser and go to: `http://localhost:5000`

## Usage

### Analyzing Product Images
1. Click "Get Started" on the homepage
2. Drag and drop a product image or click to browse
3. Wait for AI analysis
4. View results:
   - ✅ Safe products show green confirmation
   - ⚠️ Unsafe products show highlighted ingredients with side effects

### Searching Ingredients
1. Enter an ingredient name in the search bar
2. Click "Search" or press Enter
3. View safety status and potential side effects

### Viewing History
1. Switch between "Search History" and "Image History" tabs
2. View all past searches and analyzed images
3. See timestamps and results

## Project Structure

```
Ingredient Inspector/
├── app.py                      # Flask backend application
├── main.py                     # Original Tkinter application
├── harmful_ingredients.xlsx    # Database of harmful ingredients
├── requirements.txt            # Python dependencies
├── README.md                   # This file
├── templates/
│   ├── index.html             # Homepage
│   └── dashboard.html         # Dashboard interface
├── uploads/                    # Uploaded images (auto-created)
└── ingredient_history.db      # SQLite database (auto-created)
```

## Technology Stack

### Backend
- **Flask**: Web framework
- **OpenCV**: Image processing
- **Pytesseract**: OCR text extraction
- **Sentence Transformers**: NLP for ingredient matching
- **Google Gemini AI**: Side effect information
- **SQLite**: History storage

### Frontend
- **HTML5/CSS3**: Modern responsive design
- **JavaScript**: Interactive functionality
- **Gradient UI**: Beautiful purple gradient theme

## Database Schema

### search_history
- `id`: Primary key
- `ingredient`: Searched ingredient name
- `is_safe`: Boolean safety status
- `side_effects`: Detailed side effects
- `timestamp`: Search time

### image_history
- `id`: Primary key
- `filename`: Uploaded image filename
- `result`: SAFE or UNSAFE
- `unsafe_ingredients`: JSON array of harmful ingredients
- `timestamp`: Upload time

## API Endpoints

### GET /
Homepage

### GET /dashboard
Dashboard interface

### POST /api/analyze-image
Analyze uploaded product image
- **Input**: Form data with image file
- **Output**: JSON with safety status, ingredients, and highlighted image

### POST /api/search-ingredient
Search for ingredient safety
- **Input**: JSON with ingredient name
- **Output**: JSON with safety status and side effects

### GET /api/search-history
Get search history
- **Output**: JSON array of past searches

### GET /api/image-history
Get image analysis history
- **Output**: JSON array of past image analyses

## Features in Detail

### State Space Search Algorithm
Uses cosine similarity between ingredient embeddings to match products against harmful ingredients database, even with:
- Spelling variations
- OCR errors
- Different formatting
- Partial matches

### Image Highlighting
Automatically highlights detected harmful ingredients in uploaded images with:
- Red bounding boxes
- Ingredient labels
- Semi-transparent overlay

### Responsive Design
- Works on desktop, tablet, and mobile devices
- Adaptive grid layouts
- Touch-friendly interface

## Troubleshooting

### Tesseract not found
- Ensure Tesseract is installed
- Update the path in `app.py` line 23 if installed in different location

### API Key errors
- Verify your Google Gemini API key is valid
- Check API quota limits

### Image upload fails
- Ensure file is JPG, PNG, or BMP format
- Check file size is under 16MB

### Database errors
- Delete `ingredient_history.db` to reset
- Ensure write permissions in project directory

## Future Enhancements

- [ ] User authentication and profiles
- [ ] Export analysis reports as PDF
- [ ] Mobile app version
- [ ] Multi-language support
- [ ] Ingredient alternatives suggestions
- [ ] Batch image processing
- [ ] Integration with product databases

## License

This project is for educational purposes.

## Contributors

Developed as part of AI-Based Ingredient Risk Indicator project.

## Support

For issues or questions, please refer to the project documentation or contact the development team.
