# 🚀 HOW TO RUN THE APPLICATION

## ⚠️ IMPORTANT: Path Issue

Your current path is TOO LONG for Windows:
```
C:\Users\sasid\OneDrive\Documents\Desktop\Cosmetic_Ingredient_Risk_Indicator-main\AI_Based_Ingredient_Risk_Indicator_Code\
```

This causes the error: **"The filename or extension is too long"**

---

## ✅ SOLUTION: Move to Shorter Path

### Option 1: Move to C:\ (RECOMMENDED - Shortest Path)

1. **Open File Explorer**
2. **Navigate to:**
   ```
   C:\Users\sasid\OneDrive\Documents\Desktop\Cosmetic_Ingredient_Risk_Indicator-main\
   ```
3. **Copy the folder:** `AI_Based_Ingredient_Risk_Indicator_Code`
4. **Paste it to:** `C:\`
5. **Rename it to:** `IngredientApp` (shorter name)
6. **Final path will be:** `C:\IngredientApp\`

### Option 2: Move to Desktop Root

1. **Copy:** `AI_Based_Ingredient_Risk_Indicator_Code`
2. **Paste to:** `C:\Users\sasid\Desktop\`
3. **Rename to:** `IngredientApp`
4. **Final path:** `C:\Users\sasid\Desktop\IngredientApp\`

---

## 🎯 STEP-BY-STEP INSTRUCTIONS

### Step 1: Move the Project (Choose Option 1 or 2 above)

**After moving, your new path should be:**
- `C:\IngredientApp\` (Option 1 - BEST)
- OR `C:\Users\sasid\Desktop\IngredientApp\` (Option 2)

### Step 2: Open Command Prompt in New Location

**Method A - Using File Explorer:**
1. Open File Explorer
2. Navigate to the new location (e.g., `C:\IngredientApp\`)
3. Click in the address bar
4. Type: `cmd`
5. Press Enter

**Method B - Using Run:**
1. Press `Win + R`
2. Type: `cmd`
3. Press Enter
4. Type: `cd C:\IngredientApp`
5. Press Enter

### Step 3: Delete Old Virtual Environment (if exists)

```bash
rmdir /s /q venv
```

### Step 4: Run the Setup Script

```bash
setup_and_run.bat
```

This will:
- ✅ Create a fresh virtual environment
- ✅ Install all required packages
- ✅ Start the Flask server

### Step 5: Access the Application

Once you see:
```
* Running on http://127.0.0.1:5000
```

Open your browser and go to:
```
http://localhost:5000
```

---

## 📋 COMPLETE COMMAND SEQUENCE

After moving to `C:\IngredientApp\`:

```bash
# Open Command Prompt in C:\IngredientApp\

# Delete old venv if exists
rmdir /s /q venv

# Run setup script
setup_and_run.bat

# Wait for "Running on http://127.0.0.1:5000"

# Open browser to: http://localhost:5000
```

---

## 🔧 IF YOU WANT TO STAY IN CURRENT LOCATION

If you cannot move the project, enable long paths in Windows:

### Enable Long Paths (Administrator Required)

1. **Press `Win + R`**
2. **Type:** `regedit`
3. **Navigate to:**
   ```
   HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Control\FileSystem
   ```
4. **Find:** `LongPathsEnabled`
5. **Set value to:** `1`
6. **Restart computer**

Then run:
```bash
cd "C:\Users\sasid\OneDrive\Documents\Desktop\Cosmetic_Ingredient_Risk_Indicator-main\AI_Based_Ingredient_Risk_Indicator_Code"
rmdir /s /q venv
setup_and_run.bat
```

---

## ✅ VERIFICATION CHECKLIST

Before running, ensure:

- [ ] Project moved to shorter path (under 100 characters)
- [ ] Command Prompt opened in project directory
- [ ] Old `venv` folder deleted
- [ ] Python 3.8+ installed
- [ ] Tesseract OCR installed
- [ ] API key configured in `app.py` (line 29)

---

## 🎯 QUICK START (After Moving)

```bash
# 1. Open Command Prompt in new location
cd C:\IngredientApp

# 2. Clean up
rmdir /s /q venv

# 3. Run
setup_and_run.bat

# 4. Open browser
# Go to: http://localhost:5000
```

---

## 📞 TROUBLESHOOTING

### Error: "Python not found"
- Install Python 3.8+ from python.org
- Check "Add Python to PATH" during installation

### Error: "Tesseract not found"
- Install from: https://github.com/UB-Mannheim/tesseract/wiki
- Update path in `app.py` line 34

### Error: "API key error"
- Get key from: https://makersuite.google.com/app/apikey
- Add to `app.py` line 29

### Error: Still "path too long"
- Ensure you moved to C:\IngredientApp (not copied)
- Path should be under 50 characters
- Enable long paths in Windows (see above)

---

## 🎉 SUCCESS!

When you see this in Command Prompt:
```
* Serving Flask app 'app'
* Debug mode: on
* Running on http://127.0.0.1:5000
```

✅ **Application is running!**
✅ **Open:** http://localhost:5000
✅ **Click:** "Get Started"
✅ **Upload:** Product image or search ingredient

---

## 📁 RECOMMENDED FINAL STRUCTURE

```
C:\IngredientApp\
├── app.py
├── requirements.txt
├── setup_and_run.bat
├── harmful_ingredients.xlsx
├── templates\
│   ├── index.html
│   └── dashboard.html
├── static\
│   └── style.css
└── venv\ (will be created automatically)
```

**Total path length:** ~30 characters ✅

---

**REMEMBER: The key is to move to a SHORT PATH like C:\IngredientApp\**

This will solve all path-related errors!
