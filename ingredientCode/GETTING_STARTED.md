# 🚀 Getting Started with Ingredient Inspector

Welcome to Ingredient Inspector! This guide will help you get up and running quickly.

## ⚡ Quick Start (5 Minutes)

### 1️⃣ Install Prerequisites
- **Python 3.8+**: https://www.python.org/downloads/
- **Tesseract OCR**: https://github.com/UB-Mannheim/tesseract/wiki
- **Gemini API Key**: https://makersuite.google.com/app/apikey

### 2️⃣ Configure
1. Open `app.py`
2. Line 29: Add your Gemini API key
3. Line 34: Verify Tesseract path (if needed)

### 3️⃣ Run
**Windows**: Double-click `run.bat`
**Mac/Linux**: 
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

### 4️⃣ Access
Open browser: http://localhost:5000

---

## 🎯 What Can You Do?

### 📸 Analyze Product Images
1. Click "Get Started" on homepage
2. Upload/drag product image
3. Get instant safety analysis
4. See highlighted harmful ingredients
5. View detailed side effects

### 🔍 Search Ingredients
1. Type ingredient name
2. Get safety status
3. See potential side effects
4. Auto-saved to history

### 📊 Track History
- View all past searches
- Review analyzed images
- See timestamps
- Quick reference

---

## 📁 Project Structure

```
Ingredient Inspector/
├── app.py                  ← Main application
├── templates/
│   ├── index.html         ← Homepage
│   └── dashboard.html     ← Dashboard
├── static/
│   └── style.css          ← Additional styles
├── requirements.txt       ← Dependencies
├── run.bat               ← Windows launcher
├── harmful_ingredients.xlsx ← Ingredient database
└── Documentation/
    ├── README.md          ← Full docs
    ├── QUICKSTART.md      ← Quick guide
    ├── INSTALLATION.md    ← Detailed setup
    └── PROJECT_OVERVIEW.md ← Architecture
```

---

## 🎨 Features Overview

### Homepage
- Modern purple gradient design
- Feature highlights
- Responsive layout
- Call-to-action button

### Dashboard
- **Left Panel**: Image upload & analysis
- **Right Panel**: Ingredient search
- **Bottom**: History tracking (dual tabs)

### AI Analysis
- OCR text extraction
- NLP ingredient matching
- Gemini AI side effects
- Visual highlighting

### Database
- SQLite for history
- Search history table
- Image history table
- Auto-timestamps

---

## 🔧 Configuration Options

### In `app.py`:

**API Key** (Line 29):
```python
GEMINI_API_KEY = 'your-key-here'
```

**Tesseract Path** (Line 34):
```python
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
```

**Port** (Line 286):
```python
app.run(debug=True, host='0.0.0.0', port=5000)
```

**Similarity Threshold** (Line 77):
```python
def state_space_search(product_ingredients, threshold=0.8):
```

---

## 📝 Usage Examples

### Example 1: Analyze Sunscreen
1. Take photo of sunscreen ingredients
2. Upload to dashboard
3. System detects: Oxybenzone (harmful)
4. Shows: Red highlight + side effects
5. Verdict: ⚠️ UNSAFE

### Example 2: Search Parabens
1. Type "parabens" in search
2. Click Search
3. Result: ⚠️ UNSAFE
4. Side effects displayed
5. Saved to history

### Example 3: Check History
1. Click "Search History" tab
2. See all past searches
3. Click "Image History" tab
4. See all analyzed products

---

## ⚠️ Common Issues & Solutions

### Issue: Tesseract not found
**Solution**: Install Tesseract and update path in `app.py`

### Issue: API key error
**Solution**: Get valid key from https://makersuite.google.com/

### Issue: Module not found
**Solution**: Run `pip install -r requirements.txt`

### Issue: Port in use
**Solution**: Change port in `app.py` or stop other app

### Issue: Upload fails
**Solution**: Check file format (JPG/PNG/BMP) and size (<16MB)

---

## 🎓 Learning Resources

### Understanding the Code

**Flask Routes**:
- `/` → Homepage
- `/dashboard` → Dashboard
- `/api/analyze-image` → Image processing
- `/api/search-ingredient` → Ingredient search
- `/api/search-history` → Get search history
- `/api/image-history` → Get image history

**Key Functions**:
- `state_space_search()` → NLP matching
- `check_safety()` → Safety analysis
- `highlight_ingredients()` → Image highlighting
- `get_ingredient_side_effects()` → AI side effects

**Database Tables**:
- `search_history` → Ingredient searches
- `image_history` → Image analyses

---

## 🚀 Next Steps

### For Users
1. ✅ Complete installation
2. ✅ Test with sample images
3. ✅ Search common ingredients
4. ✅ Explore history features
5. ✅ Analyze your products!

### For Developers
1. 📖 Read PROJECT_OVERVIEW.md
2. 🔍 Explore the codebase
3. 🧪 Add test cases
4. 🎨 Customize the UI
5. 🚀 Deploy to production

---

## 📚 Documentation Index

- **GETTING_STARTED.md** (this file) - Quick overview
- **QUICKSTART.md** - 5-minute setup guide
- **INSTALLATION.md** - Detailed installation
- **README.md** - Complete documentation
- **PROJECT_OVERVIEW.md** - Architecture & design

---

## 💡 Tips for Best Results

### Image Analysis
- Use clear, well-lit photos
- Ensure text is readable
- Avoid blurry images
- Crop to ingredient list

### Ingredient Search
- Use common names
- Try variations if not found
- Check spelling
- Search one at a time

### Performance
- First run downloads ML models (slower)
- Subsequent runs are faster
- Smaller images process quicker
- Good internet helps (AI calls)

---

## 🎯 Success Checklist

Before using the app, ensure:

- [ ] Python 3.8+ installed
- [ ] Tesseract OCR installed
- [ ] Gemini API key configured
- [ ] Dependencies installed (`pip install -r requirements.txt`)
- [ ] `harmful_ingredients.xlsx` present
- [ ] Application starts without errors
- [ ] Can access http://localhost:5000
- [ ] Homepage loads correctly
- [ ] Dashboard is accessible

---

## 🤝 Need Help?

1. **Check documentation**: Review all .md files
2. **Error messages**: Read them carefully
3. **Troubleshooting**: See INSTALLATION.md
4. **Verify setup**: Complete checklist above
5. **Test basics**: Try simple operations first

---

## 🌟 What Makes This Special?

✨ **AI-Powered**: Uses advanced NLP and Gemini AI
🎯 **Accurate**: Handles spelling variations and OCR errors
🚀 **Fast**: Instant analysis and results
📱 **Responsive**: Works on all devices
📊 **Comprehensive**: Search, analyze, and track history
🎨 **Beautiful**: Modern gradient UI design
🔒 **Secure**: Local database, no data sharing
📚 **Well-Documented**: Extensive guides and docs

---

## 🎉 Ready to Start!

You're all set! Here's what to do now:

1. **Launch the app**: Run `run.bat` or `python app.py`
2. **Open browser**: Go to http://localhost:5000
3. **Click "Get Started"**: Access the dashboard
4. **Upload an image**: Test the analysis
5. **Search ingredients**: Try the search feature
6. **Check history**: See your past activities

**Protect your skin with AI! 🔬✨**

---

*Built with ❤️ for safer cosmetic choices*
