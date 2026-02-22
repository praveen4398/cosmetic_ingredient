# Quick Start Guide - Ingredient Inspector

## 🚀 Get Started in 5 Minutes

### Step 1: Install Prerequisites

#### 1.1 Install Python
- Download Python 3.8+ from: https://www.python.org/downloads/
- During installation, check "Add Python to PATH"

#### 1.2 Install Tesseract OCR
- Download from: https://github.com/UB-Mannheim/tesseract/wiki
- Install to default location: `C:\Program Files\Tesseract-OCR\`
- If you install elsewhere, update the path in `app.py` line 34

#### 1.3 Get Google Gemini API Key
1. Go to: https://makersuite.google.com/app/apikey
2. Sign in with your Google account
3. Click "Create API Key"
4. Copy your API key

### Step 2: Configure the Application

1. Open `app.py` in a text editor
2. Find line 29 and replace `YOUR_GEMINI_API_KEY_HERE` with your actual API key:
   ```python
   GEMINI_API_KEY = 'your-actual-api-key-here'
   ```
3. Save the file

### Step 3: Run the Application

#### Option A: Using the Batch File (Easiest)
1. Double-click `run.bat`
2. Wait for dependencies to install
3. The application will start automatically

#### Option B: Manual Setup
1. Open Command Prompt in the project directory
2. Create virtual environment:
   ```bash
   python -m venv venv
   ```
3. Activate virtual environment:
   ```bash
   venv\Scripts\activate
   ```
4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
5. Run the application:
   ```bash
   python app.py
   ```

### Step 4: Access the Application

1. Open your web browser
2. Go to: `http://localhost:5000`
3. Click "Get Started" to access the dashboard

## 📱 Using the Application

### Analyze Product Images
1. Click the upload area or drag & drop an image
2. Wait for AI analysis (5-10 seconds)
3. View results:
   - Green = Safe product ✅
   - Red = Unsafe ingredients detected ⚠️
4. See highlighted ingredients and side effects

### Search Ingredients
1. Type ingredient name in search box
2. Click "Search" or press Enter
3. View safety status and side effects

### View History
1. Click "Search History" tab for ingredient searches
2. Click "Image History" tab for analyzed images
3. See all past activities with timestamps

## 🔧 Troubleshooting

### "Tesseract not found" Error
- Ensure Tesseract is installed
- Check the path in `app.py` line 34 matches your installation

### "API Key Error"
- Verify you replaced the placeholder API key
- Check your API key is valid at https://makersuite.google.com/

### "harmful_ingredients.xlsx not found"
- Ensure the Excel file is in the same directory as `app.py`
- The file should contain harmful ingredients list

### Port Already in Use
- Another application is using port 5000
- Stop the other application or change port in `app.py` line 286:
  ```python
  app.run(debug=True, host='0.0.0.0', port=5001)  # Changed to 5001
  ```

### Image Upload Fails
- Check file format (JPG, PNG, BMP only)
- Ensure file size is under 16MB
- Try a different image

## 💡 Tips

- **Better Results**: Use clear, well-lit images of ingredient lists
- **Faster Analysis**: Smaller images process faster
- **Search Tips**: Search by common ingredient names
- **History**: Use history to track products you've checked

## 📞 Need Help?

- Check the full README.md for detailed documentation
- Review the troubleshooting section
- Ensure all prerequisites are properly installed

## 🎯 Next Steps

After getting started:
1. Test with sample product images
2. Search common cosmetic ingredients
3. Explore the history features
4. Customize the harmful ingredients database

---

**Ready to protect your skin? Start analyzing now!** 🔬✨
