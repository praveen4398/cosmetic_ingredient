# System Flow & Architecture

Visual representation of how the Ingredient Inspector works.

## 🔄 Overall System Flow

```
┌─────────────┐
│    USER     │
└──────┬──────┘
       │
       ▼
┌─────────────────────────────────┐
│      WEB BROWSER                │
│  (Homepage / Dashboard)         │
└──────┬──────────────────────────┘
       │
       ▼
┌─────────────────────────────────┐
│     FLASK APPLICATION           │
│  (app.py - Backend Server)      │
└──────┬──────────────────────────┘
       │
       ├──────────────┬──────────────┬──────────────┐
       ▼              ▼              ▼              ▼
   ┌────────┐   ┌─────────┐   ┌──────────┐   ┌─────────┐
   │  OCR   │   │   NLP   │   │ Gemini   │   │Database │
   │Engine  │   │ Model   │   │   AI     │   │ SQLite  │
   └────────┘   └─────────┘   └──────────┘   └─────────┘
```

---

## 📸 Image Analysis Flow

```
START: User uploads image
       │
       ▼
┌──────────────────────────┐
│ 1. Image Upload          │
│    - Drag & drop or      │
│      browse file         │
│    - Validate format     │
│    - Save to uploads/    │
└──────┬───────────────────┘
       │
       ▼
┌──────────────────────────┐
│ 2. OCR Processing        │
│    - Pytesseract         │
│    - Extract text        │
│    - Get bounding boxes  │
└──────┬───────────────────┘
       │
       ▼
┌──────────────────────────┐
│ 3. Text Parsing          │
│    - Split by commas     │
│    - Clean whitespace    │
│    - Lowercase           │
└──────┬───────────────────┘
       │
       ▼
┌──────────────────────────┐
│ 4. NLP Analysis          │
│    - Generate embeddings │
│    - Compare with        │
│      harmful database    │
│    - Calculate similarity│
│    - Threshold: 0.8      │
└──────┬───────────────────┘
       │
       ▼
┌──────────────────────────┐
│ 5. Match Detection       │
│    - Find unsafe items   │
│    - Filter confirmed    │
└──────┬───────────────────┘
       │
       ▼
┌──────────────────────────┐
│ 6. AI Side Effects       │
│    - For each unsafe     │
│    - Call Gemini API     │
│    - Get side effects    │
└──────┬───────────────────┘
       │
       ▼
┌──────────────────────────┐
│ 7. Image Highlighting    │
│    - Find text positions │
│    - Draw red boxes      │
│    - Add labels          │
└──────┬───────────────────┘
       │
       ▼
┌──────────────────────────┐
│ 8. Save to Database      │
│    - Store filename      │
│    - Store result        │
│    - Store ingredients   │
│    - Add timestamp       │
└──────┬───────────────────┘
       │
       ▼
┌──────────────────────────┐
│ 9. Return Results        │
│    - Safety verdict      │
│    - Ingredient list     │
│    - Side effects        │
│    - Highlighted image   │
└──────┬───────────────────┘
       │
       ▼
END: Display on dashboard
```

---

## 🔍 Ingredient Search Flow

```
START: User enters ingredient name
       │
       ▼
┌──────────────────────────┐
│ 1. Input Validation      │
│    - Trim whitespace     │
│    - Convert to lowercase│
└──────┬───────────────────┘
       │
       ▼
┌──────────────────────────┐
│ 2. Database Lookup       │
│    - Check if in         │
│      harmful_ingredients │
│      list                │
└──────┬───────────────────┘
       │
       ├─── YES ───┐        │
       │           ▼        │
       │    ┌──────────┐   │
       │    │ UNSAFE   │   │
       │    └──────────┘   │
       │                   │
       └─── NO ────┐       │
                   ▼       │
            ┌──────────┐   │
            │  SAFE    │   │
            └──────────┘   │
                   │       │
       ┌───────────┴───────┘
       ▼
┌──────────────────────────┐
│ 3. Get Side Effects      │
│    - Call Gemini API     │
│    - Generate info       │
└──────┬───────────────────┘
       │
       ▼
┌──────────────────────────┐
│ 4. Save to History       │
│    - Store ingredient    │
│    - Store safety status │
│    - Store side effects  │
│    - Add timestamp       │
└──────┬───────────────────┘
       │
       ▼
┌──────────────────────────┐
│ 5. Return Results        │
│    - Ingredient name     │
│    - Safety status       │
│    - Side effects text   │
└──────┬───────────────────┘
       │
       ▼
END: Display on dashboard
```

---

## 🗄️ Database Schema

```
┌─────────────────────────────────────┐
│      ingredient_history.db          │
├─────────────────────────────────────┤
│                                     │
│  ┌──────────────────────────────┐  │
│  │    search_history            │  │
│  ├──────────────────────────────┤  │
│  │ id (PK)        INTEGER       │  │
│  │ ingredient     TEXT          │  │
│  │ is_safe        BOOLEAN       │  │
│  │ side_effects   TEXT          │  │
│  │ timestamp      DATETIME      │  │
│  └──────────────────────────────┘  │
│                                     │
│  ┌──────────────────────────────┐  │
│  │    image_history             │  │
│  ├──────────────────────────────┤  │
│  │ id (PK)           INTEGER    │  │
│  │ filename          TEXT       │  │
│  │ result            TEXT       │  │
│  │ unsafe_ingredients TEXT      │  │
│  │ timestamp         DATETIME   │  │
│  └──────────────────────────────┘  │
│                                     │
└─────────────────────────────────────┘
```

---

## 🧠 NLP Matching Algorithm

```
Input: Product ingredients list
Output: List of unsafe ingredients

┌─────────────────────────────────┐
│ 1. Load Harmful Database        │
│    - Read from Excel            │
│    - Create list                │
└──────┬──────────────────────────┘
       │
       ▼
┌─────────────────────────────────┐
│ 2. Generate Embeddings          │
│    - Product ingredients        │
│    - Harmful ingredients        │
│    - Use SentenceTransformer    │
└──────┬──────────────────────────┘
       │
       ▼
┌─────────────────────────────────┐
│ 3. Calculate Similarity Matrix  │
│    - Cosine similarity          │
│    - All pairs comparison       │
└──────┬──────────────────────────┘
       │
       ▼
┌─────────────────────────────────┐
│ 4. State Space Search           │
│    For each product ingredient: │
│      For each harmful item:     │
│        If similarity >= 0.8:    │
│          Add to unsafe list     │
│          Break (move to next)   │
└──────┬──────────────────────────┘
       │
       ▼
┌─────────────────────────────────┐
│ 5. Return Unique Matches        │
│    - Remove duplicates          │
│    - Return list                │
└─────────────────────────────────┘
```

---

## 🎨 Frontend Architecture

```
┌─────────────────────────────────────────┐
│           index.html (Homepage)         │
├─────────────────────────────────────────┤
│  - Hero section                         │
│  - Feature cards (4)                    │
│  - CTA button → /dashboard              │
│  - Gradient background                  │
│  - Responsive design                    │
└─────────────────────────────────────────┘

┌─────────────────────────────────────────┐
│       dashboard.html (Main App)         │
├─────────────────────────────────────────┤
│                                         │
│  ┌─────────────────────────────────┐   │
│  │  Left Panel: Image Upload       │   │
│  │  - Drag & drop area             │   │
│  │  - Loading spinner              │   │
│  │  - Results display              │   │
│  │  - Highlighted image            │   │
│  └─────────────────────────────────┘   │
│                                         │
│  ┌─────────────────────────────────┐   │
│  │  Right Panel: Search            │   │
│  │  - Search input                 │   │
│  │  - Search button                │   │
│  │  - Results display              │   │
│  └─────────────────────────────────┘   │
│                                         │
│  ┌─────────────────────────────────┐   │
│  │  Bottom: History                │   │
│  │  - Tab switcher                 │   │
│  │  - Search history list          │   │
│  │  - Image history list           │   │
│  └─────────────────────────────────┘   │
│                                         │
└─────────────────────────────────────────┘
```

---

## 🔌 API Endpoints

```
┌────────────────────────────────────────┐
│  GET /                                 │
│  Returns: Homepage HTML                │
└────────────────────────────────────────┘

┌────────────────────────────────────────┐
│  GET /dashboard                        │
│  Returns: Dashboard HTML               │
└────────────────────────────────────────┘

┌────────────────────────────────────────┐
│  POST /api/analyze-image               │
│  Input: Form data with image file      │
│  Process:                              │
│    1. Save image                       │
│    2. OCR extraction                   │
│    3. NLP analysis                     │
│    4. Get side effects                 │
│    5. Highlight image                  │
│    6. Save to database                 │
│  Returns: JSON with results            │
└────────────────────────────────────────┘

┌────────────────────────────────────────┐
│  POST /api/search-ingredient           │
│  Input: JSON with ingredient name      │
│  Process:                              │
│    1. Check harmful database           │
│    2. Get side effects from AI         │
│    3. Save to database                 │
│  Returns: JSON with safety info        │
└────────────────────────────────────────┘

┌────────────────────────────────────────┐
│  GET /api/search-history               │
│  Process:                              │
│    1. Query search_history table       │
│    2. Order by timestamp DESC          │
│    3. Limit 50                         │
│  Returns: JSON array of searches       │
└────────────────────────────────────────┘

┌────────────────────────────────────────┐
│  GET /api/image-history                │
│  Process:                              │
│    1. Query image_history table        │
│    2. Order by timestamp DESC          │
│    3. Limit 50                         │
│  Returns: JSON array of images         │
└────────────────────────────────────────┘
```

---

## 🔐 Security Flow

```
┌─────────────────────────────────┐
│  File Upload Security           │
├─────────────────────────────────┤
│  1. Check file extension        │
│     - Allow: jpg, png, bmp      │
│     - Reject others             │
│                                 │
│  2. Check file size             │
│     - Max: 16MB                 │
│     - Reject larger             │
│                                 │
│  3. Secure filename             │
│     - Use secure_filename()     │
│     - Add timestamp prefix      │
│                                 │
│  4. Isolated storage            │
│     - Save to uploads/ only     │
│     - No execution permissions  │
└─────────────────────────────────┘

┌─────────────────────────────────┐
│  Database Security              │
├─────────────────────────────────┤
│  1. Parameterized queries       │
│     - Prevent SQL injection     │
│                                 │
│  2. Local storage only          │
│     - No remote access          │
│                                 │
│  3. No sensitive data           │
│     - No personal info stored   │
└─────────────────────────────────┘

┌─────────────────────────────────┐
│  API Key Security               │
├─────────────────────────────────┤
│  1. Environment variables       │
│     - Support for .env          │
│                                 │
│  2. .gitignore                  │
│     - Exclude from version      │
│       control                   │
│                                 │
│  3. Config file                 │
│     - Separate configuration    │
└─────────────────────────────────┘
```

---

## 📊 Data Flow Diagram

```
┌──────────┐
│  Image   │
└────┬─────┘
     │
     ▼
┌─────────────┐      ┌──────────────┐
│ Tesseract   │─────▶│  Raw Text    │
│    OCR      │      └──────┬───────┘
└─────────────┘             │
                            ▼
                    ┌──────────────┐
                    │  Ingredient  │
                    │    List      │
                    └──────┬───────┘
                           │
                           ▼
┌─────────────┐      ┌──────────────┐
│  Harmful    │      │  Sentence    │
│ Ingredients │─────▶│ Transformer  │
│  Database   │      │   Matching   │
└─────────────┘      └──────┬───────┘
                            │
                            ▼
                    ┌──────────────┐
                    │   Unsafe     │
                    │ Ingredients  │
                    └──────┬───────┘
                           │
                           ▼
┌─────────────┐      ┌──────────────┐
│  Gemini AI  │─────▶│ Side Effects │
└─────────────┘      └──────┬───────┘
                            │
                            ▼
                    ┌──────────────┐
                    │   Results    │
                    │   Display    │
                    └──────────────┘
```

---

## 🎯 Component Interaction

```
┌─────────────────────────────────────────────┐
│              User Interface                 │
│  (HTML/CSS/JavaScript in Browser)           │
└──────────────┬──────────────────────────────┘
               │
               │ HTTP Requests
               │
┌──────────────▼──────────────────────────────┐
│           Flask Application                 │
│  ┌─────────────────────────────────────┐   │
│  │  Routes & Request Handlers          │   │
│  └──────────┬──────────────────────────┘   │
│             │                               │
│  ┌──────────▼──────────────────────────┐   │
│  │  Core Processing Functions          │   │
│  │  - check_safety()                   │   │
│  │  - state_space_search()             │   │
│  │  - highlight_ingredients()          │   │
│  └──────────┬──────────────────────────┘   │
└─────────────┼───────────────────────────────┘
              │
    ┌─────────┼─────────┬─────────┬──────────┐
    │         │         │         │          │
┌───▼───┐ ┌──▼──┐ ┌────▼────┐ ┌──▼────┐ ┌──▼───┐
│ OCR   │ │ NLP │ │ Gemini  │ │  DB   │ │ File │
│Engine │ │Model│ │   AI    │ │SQLite │ │System│
└───────┘ └─────┘ └─────────┘ └───────┘ └──────┘
```

---

This diagram shows the complete system architecture and data flow of the Ingredient Inspector application.
