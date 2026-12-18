# AI-Assisted and Explainable API for Intelligent Mapping of NAMASTE and ICD-11 TM2 Terminologies in Indian EMR Systems

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-3.0%2B-black.svg)](https://flask.palletsprojects.com/)
[![scikit-learn](https://img.shields.io/badge/scikit--learn-1.3%2B-orange.svg)](https://scikit-learn.org/)
[![Bootstrap](https://img.shields.io/badge/Bootstrap-5.3-purple.svg)](https://getbootstrap.com/)
[![Database](https://img.shields.io/badge/Database-MySQL%20%7C%20SQLite-teal.svg)](https://www.mysql.com/)
[![Multilingual](https://img.shields.io/badge/Languages-English%20%7C%20हिन्दी%20%7C%20मराठी-success.svg)](#)

A user-friendly, multilingual healthcare web portal implementing the research innovation:
**"AI-Assisted and Explainable API for Intelligent Mapping of NAMASTE and ICD-11 TM2 Terminologies in Indian EMR Systems."**

The portal enables authorized healthcare professionals to enter medical terms in **English**, **Hindi (हिन्दी)**, or **Marathi (मराठी)** using one language selector and map them to standardized **NAMASTE (National AYUSH Morbidity and Standardized Terminologies Electronic)** codes and **WHO ICD-11 Traditional Medicine Module 2 (TM2)** codes, complete with confidence scores, plain-language explanations, and human-in-the-loop clinical expert review.

---

## 1. Portal Design & Workflow

The portal follows a clean, single-page workflow designed with a professional blue, green, and white theme:

```mermaid
flowchart TD
    Step1["STEP 1: Select Portal Language\n(English / हिन्दी / मराठी)"] --> Step2["STEP 2: Enter Medical Term\n(English, Hindi, Marathi, Punjabi, Gujarati, Tamil, or Odia)"]
    Step2 --> Step3["STEP 3: Click 'Find Matching Term'\n(AI Engine: Normalization + TF-IDF + Cosine Sim)"]
    Step3 --> Step4["STEP 4: Display Mapping Result Card\n(Matched Term, NAMASTE & ICD-11 TM2 Codes, Confidence)"]
    Step4 --> Step5["STEP 5: Simple Explainable AI (XAI)\n(Plain-language explanation in English, Hindi, Marathi, Punjabi, Gujarati, Tamil, or Odia)"]
    Step5 --> Step6{"Confidence & Status Check"}
    Step6 -->|">= 85% Strong similarity"| Green["Possible Match (Doctor verification required)"]
    Step6 -->|"50% - 84% Review"| Orange["Requires Expert Review (Orange)"]
    Step6 -->|"< 50% Low"| Red["No Suitable Match Found (Red)"]
    Green --> Step7["STEP 6: Clinical Expert Review\n(Approve / Reject / Further Review)"]
    Orange --> Step7
    Step7 --> Step8["STEP 7: Final Result & Verification\n(Audit Summary & JSON / CSV Export)"]
```

---

## 2. Key Innovation Features

### 1. Multilingual Interface & Processing (English, Hindi, Marathi)
- **Single Language Selector**: One dropdown controls the portal interface language and the selected input language (English, Hindi, Marathi, Punjabi, Gujarati, Tamil, or Odia).
- All interface labels, instructions, status messages, result cards, confidence notes, and review forms instantly update in the selected language.
- Users can type medical terms in **English**, **Hindi (Devanagari or Romanized)**, or **Marathi (Devanagari)**.
- Cross-lingual semantic dictionary matches terms even when the input language differs from the stored catalog language.

### 2. NAMASTE & ICD-11 TM2 Demonstration Dataset
- Curated demonstration dataset of 25+ AYUSH conditions (Ayurveda, Siddha, Unani) with:
  - **NAMASTE Code** (e.g., `NAM-AYU-0104`, `NAM-AYU-0012`)
  - **WHO ICD-11 TM2 Code** (e.g., `TM2-DD50`, `TM2-AA10`)
  - **ICD-11 Biomedicine Dual Code** (e.g., `5A11`, `MG45`)
  - Terms and descriptions in English, Hindi, and Marathi.
  - Clearly labelled as sample data for academic and evaluation purposes.

### 3. AI-Assisted Matching Logic
- **Text Normalization**: Strips punctuation, handles Devanagari Unicode, collapses whitespace, and expands clinical acronyms.
- **Exact & Canonical Name Matching**: Verifies exact term and direct synonym concordance (100% / 97%).
- **Multilingual TF-IDF & Cosine Similarity**: Uses sublinear term frequency with n-gram extraction (1-3) and token overlap across title, Devanagari names, and clinical scope descriptions.
- **Candidate Ambiguity Triage**: Automatically flags close competing diagnoses (differential diagnosis) for expert review.

### 4. Simple, Plain-Language Explanations (XAI)
- Eliminates difficult AI and medical jargon.
- Generates short, clear sentences understandable to ordinary patients:
  - **English**: *"The system found a term that has a similar meaning to the term you entered. This is a possible match, but a medical expert should verify it before final use."*
  - **Hindi**: *"सिस्टम को आपके द्वारा दर्ज किए गए शब्द से मिलता-जुलता एक शब्द मिला है। यह एक संभावित मिलान है। अंतिम उपयोग से पहले चिकित्सा विशेषज्ञ से इसकी जाँच करवाएँ।"*
  - **Marathi**: *"तुम्ही दिलेल्या संज्ञेशी मिळती-जुळती संज्ञा सिस्टमला सापडली आहे. हा एक संभाव्य जुळणारा पर्याय आहे. अंतिम वापरापूर्वी वैद्यकीय तज्ज्ञांकडून त्याची तपासणी करून घ्या."*

### 5. Confidence Indicator & Transparent Status
- **Progress Bar** with 3 distinct color tiers:
  - <span style="color:#10b981; font-weight:bold;">Possible Match Found (Green)</span>: Score &ge; 85%, still subject to doctor verification.
  - <span style="color:#f59e0b; font-weight:bold;">Requires Expert Review (Orange)</span>: Score 50% &ndash; 84% or competing candidate ambiguity.
  - <span style="color:#ef4444; font-weight:bold;">No Suitable Match Found (Red)</span>: Score &lt; 50%; no code candidate is displayed as a match.
- **Guidance Note**: Explains that higher similarity does not guarantee identical clinical meaning.

### 6. Automated Expert Review Requirement Metric
- Calculated dynamically by the AI matching engine based on clinical ambiguity, score thresholds, and candidate distance.
- Displayed purely in clear, transparent **percentages (%)** (e.g., `88.0%` for complex conditions, `3.0%` for exact matches).
- Avoids manual clutter or unnecessary forms while directly communicating clinical review urgency to medical officers and EMR operators.

### 7. Final Result & Data Export
- Displays verified record summary.
- One-click buttons to download the record as **JSON** or **CSV** (UTF-8 encoded with BOM for proper Excel Devanagari display).
- Recent Mappings Audit Trail table shows all historical mappings stored in the database.

---

## 3. Technology Stack

| Layer | Technology |
| :--- | :--- |
| **Frontend** | HTML5, CSS3, JavaScript (ES6+), Bootstrap 5.3, Bootstrap Icons 1.11 |
| **Backend** | Python 3.10+ / Python 3.13, Flask 3.0+ |
| **Database** | **MySQL 8.x** (with automatic zero-config **SQLite** fallback) |
| **Matching Algorithms** | Normalization, Exact Match, Multilingual Synonym Index, TF-IDF Vectorization, Cosine Similarity (`scikit-learn`), Jaccard Token Overlap |
| **Data Formats** | RESTful JSON APIs, CSV Export, JSON Export |

---

## 4. Project Folder Structure

```
medical-terminology-mapper/
├── app.py                      # Flask application factory & web routes
├── config.py                   # App configuration & DB switch (MySQL / SQLite)
├── run.py                      # Startup script with UTF-8 Windows console support
├── requirements.txt            # Python dependencies
├── README.md                   # Complete documentation & college presentation guide
├── test_system.py              # Automated 10-point system verification suite
├── start.bat                   # 1-click Windows batch launcher (runs portal)
├── test.bat                    # 1-click Windows batch launcher (runs test suite)
├── api/
│   ├── __init__.py
│   └── routes.py               # REST API endpoints (/api/mapping, /api/export)
├── database/
│   ├── __init__.py
│   ├── db.py                   # SQLAlchemy engine & session manager
│   ├── models.py               # ORM models (TerminologyRecord, MappingRecord, ExpertReview)
│   ├── schema.sql              # MySQL DDL schema script with utf8mb4 encoding
│   ├── seed_data.py            # Master NAMASTE & ICD-11 TM2 demonstration dataset
│   └── medical_terms.db        # Auto-created SQLite database (zero-config mode)
├── engine/
│   ├── __init__.py
│   ├── normalizer.py           # Multilingual text cleaning & Devanagari processing
│   ├── matcher.py              # Multi-stage TF-IDF & cosine similarity matching engine
│   └── explainability.py       # Plain-language explanation generator (EN, HI, MR)
├── static/
│   ├── css/
│   │   └── portal.css          # Healthcare blue, green, and white responsive stylesheet
│   └── js/
│       └── portal.js           # Multilingual UI dictionary & single-page controller
└── templates/
    └── portal.html             # Single main page portal template
```

---

## 5. Step-by-Step Instructions to Run on Windows

### Prerequisites
- Windows 10 or Windows 11.
- Python 3.10+ or Anaconda Python installed.

---

### Option A: 1-Click Launch (Recommended)

1. Double-click **`start.bat`**.
2. Open your web browser and navigate to:
   ```
   http://127.0.0.1:5000
   ```

---

### Option B: Command Prompt / PowerShell

1. Open PowerShell and navigate to the project directory:
   ```powershell
   cd C:\Users\priya\.gemini\antigravity\scratch\medical-terminology-mapper
   ```

2. Start the portal:
   ```powershell
   .\start.bat
   ```
   *(Or run directly: `& "C:\ProgramData\anaconda3\python.exe" run.py`)*

3. Run verification tests:
   ```powershell
   .\test.bat
   ```
   *(Or run directly: `& "C:\ProgramData\anaconda3\python.exe" test_system.py`)*

2. *(Optional)* Install required dependencies:
   ```powershell
   pip install -r requirements.txt
   ```

3. Run the application:
   ```powershell
   python run.py
   ```
   *(If using Anaconda: `& "C:\ProgramData\anaconda3\python.exe" run.py`)*

4. Open your browser and go to:
   ```
   http://127.0.0.1:5000
   ```

---

### Option C: Running Automated Verification Tests

To verify that all 10 core subsystems (multilingual matching, database, explanations, review, exports) are working properly:
```powershell
python test_system.py
```
*(Expected output: `ALL 10 VERIFICATION TESTS PASSED SUCCESSFULLY!`)*

---

## 6. Database Setup (MySQL & SQLite)

### Default Mode: Zero-Config SQLite
The application automatically creates and seeds `database/medical_terms.db` on first run without requiring any external database installation.

### Switching to MySQL:
1. Open your MySQL client (e.g., MySQL Workbench, phpMyAdmin, or MySQL CLI).
2. Execute the provided SQL script:
   ```sql
   SOURCE database/schema.sql;
   ```
   *(This creates the database `medical_terminology_db` with `utf8mb4_unicode_ci` charset to support Hindi and Marathi text).*
3. Set environment variables or update `config.py`:
   ```powershell
   $env:DB_TYPE="mysql"
   $env:MYSQL_USER="root"
   $env:MYSQL_PASSWORD="your_password"
   $env:MYSQL_HOST="localhost"
   $env:MYSQL_PORT="3306"
   $env:MYSQL_DB="medical_terminology_db"
   ```
4. Start the application with `python run.py`.

---

## 7. Demonstration Test Cases for College Presentation

During your college presentation, demonstrate these test cases using the 1-click test chips on the portal:

| Test Case | Entered Term | Language | Mapped Concept & Code | Confidence & Status | Expected Behavior |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **1. English Strong Match** | `Madhumeha` | English | Madhumeha (`NAM-AYU-0104` / `TM2-DD50`) | **97.0%** &bull; <span style="color:green;">Possible Match Found (Green)</span> | Shows exact NAMASTE code, ICD-11 TM2 code, and high confidence progress bar. |
| **2. Hindi Multilingual** | `मधुमेह` | Hindi | Madhumeha (`NAM-AYU-0104` / `TM2-DD50`) | **97.0%** &bull; <span style="color:green;">Possible Match Found (Green)</span> | Shows Hindi explanation: *"सिस्टम ने आपके हिंदी शब्द 'मधुमेह' को मानक आयुष संकल्पना से उच्च विश्वास के साथ जोड़ दिया है।"* |
| **3. Marathi Multilingual** | `ताप` | Marathi | Jvara (`NAM-AYU-0012` / `TM2-AA10`) | **97.0%** &bull; <span style="color:green;">Possible Match Found (Green)</span> | Shows Marathi explanation: *"तुम्ही दिलेल्या संज्ञेसाठी सिस्टमला NAMASTE आणि ICD-11 TM2 डेटासेटमध्ये योग्य जुळणारा पर्याय सापडला आहे."* |
| **4. Human-in-the-Loop Review** | `सांधेदुखी` | Marathi | Amavata (`NAM-AYU-0245`) vs Sandhigata Vata (`NAM-AYU-0248`) | **88.0%** &bull; <span style="color:#d97706;">Requires Expert Review (Orange)</span> | Competing joint conditions detected; portal asks clinician to verify diagnosis. Demonstrate clicking "Approve Match" to finalize. |
| **5. Unmatched Term** | `Zyxorid-99 non-existent` | English | None | **10.4%** &bull; <span style="color:red;">No Suitable Match Found (Red)</span> | Clearly informs the user that similarity is below the 50% terminology-matching threshold. |

---

## 8. Academic Research & Demonstration Notice

> **Important Evaluation Note:**
> All medical terminology codes, NAMASTE records, and WHO ICD-11 TM2 mappings in this application are curated sample records provided for software engineering evaluation and academic demonstration purposes. The system does not replace certified clinical judgment, and text similarity scores should not be interpreted as clinically validated accuracy without qualified physician review.

---

**Developed for MCA Final Year Research Innovation Presentation.**

---

# Doctor EMR Workspace Upgrade (Academic Demonstration)

The upgraded landing page is now a doctor-oriented workspace at `http://127.0.0.1:5000/`.
The original terminology portal remains available at `/portal`, and the original mapping,
review, history, and export API routes are retained.

## Added capabilities

- Doctor dashboard with patient, visit, mapping, and pending-review counts.
- Patient registration with generated demo patient IDs.
- Clinical encounter capture: chief complaint, symptoms, duration, vitals, medical history,
  examination findings, investigations, provisional/final diagnosis, and treatment/follow-up notes.
- Diagnosis mapping from a saved visit using the existing NAMASTE / ICD-11 TM2 matcher.
- Patient and visit JSON APIs. See the API list below.
- Existing multilingual terminology matching, terminology database, mapping history,
  expert review and export functionality remain in place.

## Setup on Windows

1. Extract the ZIP file to a folder, for example `C:\NAMASTE_EMR`.
2. Install Python 3.10 or newer (64-bit recommended).
3. Open Command Prompt in the extracted project folder.
4. Create and activate a virtual environment:

   ```bat
   py -m venv .venv
   .venv\Scripts\activate
   ```

5. Install dependencies:

   ```bat
   python -m pip install --upgrade pip
   pip install -r requirements.txt
   ```

6. Start the application:

   ```bat
   python run.py
   ```

7. Open `http://127.0.0.1:5000/` in your browser. The terminology-only interface is at
   `http://127.0.0.1:5000/portal`.

You can also use `start.bat` after installing the requirements.

## New API endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/api/patients` | List recent patient profiles |
| POST | `/api/patients` | Register a patient |
| GET | `/api/patients/<id>` | Patient profile and visit history |
| GET | `/api/visits` | List recent clinical visits |
| POST | `/api/visits` | Save a clinical encounter |
| POST | `/api/visits/<id>/map` | Map the doctor's entered provisional/final diagnosis |

The existing `/api/mapping`, `/api/review/<id>`, `/api/mapping/history`, mapping detail,
and JSON/CSV export endpoints are preserved.

### Example: register a demo patient

```json
{
  "full_name": "Demo Patient",
  "age": 35,
  "gender": "Female"
}
```

### Example: save a clinical visit

```json
{
  "patient_id": 1,
  "doctor_name": "Demo Doctor",
  "chief_complaint": "Fever and weakness",
  "symptoms": "Fever, tiredness, headache",
  "duration": "3 days",
  "temperature_f": 101,
  "provisional_diagnosis": "Acute febrile illness"
}
```

## Database compatibility

The application uses SQLAlchemy `create_all`, so the two new tables (`patients` and
`clinical_visits`) are created automatically in the existing configured database. Existing
terminology and mapping tables are not dropped or overwritten. Back up `database/medical_terms.db`
before changing database files or running a migration.

## Important safety and data-quality limitations

- This is an academic prototype, not a certified clinical information system. Do not use it
  with real patient information or to make treatment decisions.
- Use synthetic/demo patient details in presentations and testing.
- The doctor remains responsible for entering and confirming the diagnosis. The visit mapping
  endpoint maps only the doctor's provisional/final diagnosis; it does not infer a disease from
  symptoms, recommend medicines, or diagnose fever, dengue, malaria, or other conditions.
- The supplied terminology dataset is labelled demonstration data. Verify every terminology,
  NAMASTE code, ICD-11 TM2 code, biomedical code, licence and source against authoritative
  current publications before describing it as official or deploying it clinically.
- Similarity/confidence values are text-matching scores, not clinical accuracy probabilities.
- Authentication, role-based authorization, encryption, consent, retention policies, security
  testing, audit governance and applicable Indian health-data compliance must be implemented
  and independently reviewed before any real-world deployment. The doctor-name field in this
  demonstration is an audit label, not verified identity authentication.


## Clinical Safety Boundary

This is a terminology-mapping research prototype, not a diagnostic or prescribing system. It must not recommend medicines, doses, or treatment. Similarity percentages are algorithmic ranking scores, not clinical accuracy or probability. Every proposed code must be checked by a qualified clinician. Scores below 50% return `NO_SUITABLE_MATCH` without displaying a code candidate; scores from 50% to 84% require manual review; scores of 85% or higher are still only possible terminology matches and require doctor verification. Thresholds are configurable research heuristics and require evaluation on a validated dataset before any real-world clinical use.


## Additional languages and localized numerals
The interface includes English, Hindi, Marathi, Punjabi, Gujarati, Tamil, and Odia. The selected interface language localizes dashboard labels and displayed numeric values (including age, visit dates, vitals and scores) using browser locale formatting. The selected language is one selector for the portal UI and mapping input language. Mapping support for Punjabi, Gujarati, Tamil, and Odia is synonym-assisted for a limited starter vocabulary; it is not a complete or officially validated medical terminology translation. Extend and clinically review the synonym catalogue before making coverage claims.

## Clinical vitals (educational display only)
- Temperature is entered and stored in degrees Celsius (°C). Existing Fahrenheit records remain readable through a compatibility conversion.
- Blood pressure is entered as systolic/diastolic mmHg (for example, 120/80). The application shows low, high-normal, Grade 1, Grade 2, or very-high reading bands as a screening aid only. A single measurement does not diagnose hypertension or hypotension.
- Pulse is entered in beats per minute (bpm); the display flags below 60 and above 100 for adult resting context. Age, symptoms, medicines, fitness and clinical setting affect interpretation.
- These thresholds are educational adult reference bands, not a substitute for current local clinical guidelines or a clinician's judgement. Emergency symptoms require urgent medical assessment regardless of the displayed band.


## Simple editable blood-pressure entry

The Doctor Workspace uses two separate editable fields:
- Systolic (SYS / top number), for example `120`.
- Diastolic (DIA / bottom number), for example `80`.

The app combines them internally as `120/80` mmHg when saving, preserving compatibility with the existing database and clinical-visit API. Edit either number directly; the assessment message updates automatically. Adult reference bands are educational flags only, not a diagnosis. Repeat measurements and clinician interpretation are required.


## Direct Celsius temperature entry

The Doctor Workspace temperature field accepts the numeric thermometer reading only (for example `37.0`). The unit `°C` is displayed beside the field and is not typed by the clinician. The backend no longer rejects readings solely because they are outside the former 25–45 °C input range; it still requires a valid finite numeric value. Clinical flags are informational and require clinician interpretation.


## Downloadable patient clinical PDF reports

The Recent Clinical Visits table now includes a **Download PDF** link for each saved visit. The report is generated from the selected visit and includes patient demographics, patient ID, doctor name, appointment date/time, recorded vitals (BP, pulse and Celsius temperature), clinical history, provisional and final diagnosis, linked NAMASTE and ICD-11 TM2 mapping codes (when a mapping exists), similarity score, mapping/review status, explanation, treatment/follow-up plan, doctor signature area and report generation date. Empty fields are labelled **Not recorded**.

Install the added dependency with `python -m pip install -r requirements.txt`, restart Flask, then use **Recent clinical visits → Download PDF**. The PDF uses English report labels; patient-entered values and terminology are reproduced from the saved record. The report is a record of clinician-entered information and terminology suggestions, not an automated diagnosis or prescription.
