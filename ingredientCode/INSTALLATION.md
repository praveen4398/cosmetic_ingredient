# Installation Guide - Ingredient Inspector

Complete step-by-step installation guide for the Ingredient Inspector application.

## 📋 Table of Contents
1. [System Requirements](#system-requirements)
2. [Installing Prerequisites](#installing-prerequisites)
3. [Setting Up the Application](#setting-up-the-application)
4. [Configuration](#configuration)
5. [Running the Application](#running-the-application)
6. [Troubleshooting](#troubleshooting)

---

## System Requirements

### Minimum Requirements
- **Operating System**: Windows 10/11, macOS 10.14+, or Linux (Ubuntu 18.04+)
- **RAM**: 4GB (8GB recommended)
- **Storage**: 2GB free space
- **Internet**: Required for AI features and initial setup

### Software Requirements
- Python 3.8 or higher
- Tesseract OCR 4.0 or higher
- Modern web browser (Chrome, Firefox, Edge, Safari)

---

## Installing Prerequisites

### 1. Install Python

#### Windows
1. Download Python from: https://www.python.org/downloads/
2. Run the installer
3. ⚠️ **IMPORTANT**: Check "Add Python to PATH" during installation
4. Click "Install Now"
5. Verify installation:
   ```cmd
   python --version
   ```
   Should display: `Python 3.x.x`

#### macOS
```bash
# Using Homebrew
brew install python3

# Verify installation
python3 --version
```

#### Linux (Ubuntu/Debian)
```bash
sudo apt update
sudo apt install python3 python3-pip python3-venv

# Verify installation
python3 --version
```

### 2. Install Tesseract OCR

#### Windows
1. Download installer from: https://github.com/UB-Mannheim/tesseract/wiki
2. Choose the latest version (e.g., `tesseract-ocr-w64-setup-v5.3.0.exe`)
3. Run the installer
4. **Default installation path**: `C:\Program Files\Tesseract-OCR\`
5. Note the installation path (you'll need it later)

#### macOS
```bash
brew install tesseract
```

#### Linux (Ubuntu/Debian)
```bash
sudo apt install tesseract-ocr
```

### 3. Get Google Gemini API Key

1. Go to: https://makersuite.google.com/app/apikey
2. Sign in with your Google account
3. Click "Create API Key"
4. Select or create a Google Cloud project
5. Copy the generated API key
6. **Save it securely** - you'll need it for configuration

---

## Setting Up the Application

### Step 1: Download the Project

If you have Git installed:
```bash
git clone <repository-url>
cd "Ingredient Inspector"
```

Or download and extract the ZIP file to your desired location.

### Step 2: Create Virtual Environment

#### Windows
```cmd
# Navigate to project directory
cd "path\to\Ingredient Inspector"

# Create virtual environment
python -m venv venv

# Activate virtual environment
venv\Scripts\activate
```

#### macOS/Linux
```bash
# Navigate to project directory
cd "path/to/Ingredient Inspector"

# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate
```

You should see `(venv)` in your command prompt.

### Step 3: Install Python Dependencies

With virtual environment activated:

```bash
# Upgrade pip
pip install --upgrade pip

# Install all requirements
pip install -r requirements.txt
```

This will install:
- Flask (web framework)
- OpenCV (image processing)
- Pytesseract (OCR)
- Sentence Transformers (NLP)
- Google Generative AI (Gemini)
- And other dependencies

**Installation may take 5-10 minutes** depending on your internet speed.

---

## Configuration

### 1. Configure Tesseract Path

Open `app.py` in a text editor and locate line 34:

```python
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
```

**If you installed Tesseract in a different location**, update this path.

#### Finding Tesseract Path

**Windows:**
- Default: `C:\Program Files\Tesseract-OCR\tesseract.exe`
- Check: Open File Explorer and navigate to the installation folder

**macOS:**
```bash
which tesseract
# Usually: /usr/local/bin/tesseract
```

**Linux:**
```bash
which tesseract
# Usually: /usr/bin/tesseract
```

### 2. Configure Google Gemini API Key

Open `app.py` and locate line 29:

```python
GEMINI_API_KEY = 'YOUR_GEMINI_API_KEY_HERE'
```

Replace `YOUR_GEMINI_API_KEY_HERE` with your actual API key:

```python
GEMINI_API_KEY = 'AIzaSyD...'  # Your actual key
```

⚠️ **Security Note**: Never commit API keys to version control!

### 3. Verify harmful_ingredients.xlsx

Ensure the file `harmful_ingredients.xlsx` exists in the project directory.

**File format:**
- Column A: Ingredient names (one per row)
- Row 1: Header (e.g., "Ingredient Name")
- Row 2+: Actual ingredient names

Example:
```
| Ingredient Name |
|----------------|
| Parabens       |
| Formaldehyde   |
| Phthalates     |
```

---

## Running the Application

### Method 1: Using Batch File (Windows - Easiest)

1. Double-click `run.bat`
2. The script will:
   - Check Python installation
   - Create/activate virtual environment
   - Install dependencies
   - Start the server
3. Wait for: "Running on http://127.0.0.1:5000"
4. Open browser to: http://localhost:5000

### Method 2: Manual Start

#### Windows
```cmd
# Activate virtual environment
venv\Scripts\activate

# Run application
python app.py
```

#### macOS/Linux
```bash
# Activate virtual environment
source venv/bin/activate

# Run application
python app.py
```

### Expected Output
```
 * Serving Flask app 'app'
 * Debug mode: on
WARNING: This is a development server. Do not use it in a production deployment.
 * Running on http://127.0.0.1:5000
Press CTRL+C to quit
```

### Accessing the Application

1. Open your web browser
2. Navigate to: `http://localhost:5000`
3. You should see the Ingredient Inspector homepage
4. Click "Get Started" to access the dashboard

---

## Troubleshooting

### Python Not Found

**Error**: `'python' is not recognized as an internal or external command`

**Solution**:
1. Reinstall Python with "Add to PATH" checked
2. Or use full path: `C:\Python3x\python.exe`
3. Try `python3` instead of `python`

### Tesseract Not Found

**Error**: `TesseractNotFoundError`

**Solution**:
1. Verify Tesseract is installed: Open Command Prompt and run `tesseract --version`
2. If not found, reinstall Tesseract
3. Update the path in `app.py` line 34
4. Restart the application

### API Key Error

**Error**: `google.api_core.exceptions.InvalidArgument: 400 API key not valid`

**Solution**:
1. Verify your API key is correct
2. Check for extra spaces or quotes
3. Ensure the key is active at https://makersuite.google.com/
4. Try generating a new API key

### Module Not Found

**Error**: `ModuleNotFoundError: No module named 'flask'`

**Solution**:
1. Ensure virtual environment is activated (you should see `(venv)`)
2. Run: `pip install -r requirements.txt`
3. If still fails, try: `pip install flask` individually

### Port Already in Use

**Error**: `OSError: [Errno 48] Address already in use`

**Solution**:
1. Another application is using port 5000
2. Stop the other application
3. Or change port in `app.py` line 286:
   ```python
   app.run(debug=True, host='0.0.0.0', port=5001)
   ```

### Excel File Not Found

**Error**: `FileNotFoundError: harmful_ingredients.xlsx`

**Solution**:
1. Ensure `harmful_ingredients.xlsx` is in the same directory as `app.py`
2. Check file name spelling (case-sensitive on Linux/macOS)
3. Verify file is not corrupted

### Image Upload Fails

**Error**: Image upload doesn't work

**Solution**:
1. Check file format (JPG, PNG, BMP only)
2. Ensure file size is under 16MB
3. Check browser console for errors (F12)
4. Verify `uploads` folder has write permissions

### Database Error

**Error**: `sqlite3.OperationalError`

**Solution**:
1. Delete `ingredient_history.db` if it exists
2. Restart the application (it will recreate the database)
3. Ensure write permissions in project directory

### Slow Performance

**Issue**: Application is slow

**Solution**:
1. First run is slower (downloading ML models)
2. Reduce image size before uploading
3. Check internet connection (required for Gemini API)
4. Close other applications to free up RAM

---

## Verification Checklist

After installation, verify everything works:

- [ ] Python installed and in PATH
- [ ] Tesseract installed and configured
- [ ] Virtual environment created and activated
- [ ] All dependencies installed
- [ ] API key configured
- [ ] harmful_ingredients.xlsx present
- [ ] Application starts without errors
- [ ] Homepage loads in browser
- [ ] Dashboard accessible
- [ ] Can upload an image
- [ ] Can search an ingredient
- [ ] History displays correctly

---

## Next Steps

Once installation is complete:

1. Read [QUICKSTART.md](QUICKSTART.md) for usage guide
2. Review [README.md](README.md) for detailed documentation
3. Check [PROJECT_OVERVIEW.md](PROJECT_OVERVIEW.md) for architecture details
4. Start analyzing products!

---

## Getting Help

If you encounter issues not covered here:

1. Check the error message carefully
2. Review the troubleshooting section
3. Ensure all prerequisites are correctly installed
4. Try restarting the application
5. Check file permissions
6. Verify internet connection

---

## Uninstallation

To remove the application:

1. Deactivate virtual environment: `deactivate`
2. Delete the project folder
3. Optionally uninstall Tesseract and Python if not needed for other projects

---

**Installation complete? Start protecting your skin! 🔬✨**
