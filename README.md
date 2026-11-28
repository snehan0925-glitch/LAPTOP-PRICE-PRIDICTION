# Laptop Price Prediction

A student project that estimates laptop prices using a Scikit-learn regression model and recommends laptops from a local SQLite catalogue. The project is organised into four member-owned folders so that each member's implementation can be reviewed separately.

The existing frontend layout is retained. The frontend sends requests to the Flask backend, and the backend connects to the machine-learning model and the laptop catalogue.

## Project Features

- Laptop price estimation using an Extra Trees regression model.
- Laptop recommendations based on budget, brand, minimum RAM and storage.
- Flask REST APIs for communication between the frontend and backend.
- SQLite database initialised from the supplied CSV dataset.
- Input validation and controlled API error responses.
- Model evaluation using MAE, RMSE and R-squared with Leave-One-Out Cross-Validation.

## Project Folder Structure

```text
Laptop Price Prediction/
│
├── member_01_backend/                 # Member 1 — Backend Development
│   ├── app.py                         # Flask application and REST API routes
│   ├── database.py                    # SQLite setup, insert, read and recommendation queries
│   ├── laptops_data.csv               # Original laptop dataset (12 records)
│   ├── requirements.txt               # Backend dependencies
│   ├── run_backend.bat                # Windows start helper
│   ├── run_backend.sh                 # macOS/Linux start helper
│   └── __init__.py
│
├── member_02_frontend/                # Member 2 — Frontend Development
│   ├── templates/
│   │   └── index.html                 # Website page
│   └── static/
│       ├── css/
│       │   └── style.css              # Website styling
│       └── js/
│           └── app.js                 # Frontend API requests and result display
│
├── member_03_ml/                      # Member 3 — ML / Model Development
│   ├── model.py                       # Data preparation, training, evaluation and prediction
│   ├── README.md                      # ML module notes
│   └── __init__.py
│
├── member_04_coordination/            # Member 4 — Coordination / Documentation
│   └── documentation/
│       ├── TEAM_RESPONSIBILITIES.md   # Member responsibilities and handover
│       ├── API_DOCUMENTATION.md       # API endpoint and JSON examples
│       └── TESTING_CHECKLIST.md       # Manual testing checklist
│
├── tests/                             # Automated API and model tests
│   ├── test_api.py
│   └── test_model.py
│
├── .gitignore                         # Excludes local/generated files
├── requirements.txt                   # Main project dependencies
├── run.py                             # Main project entry point
└── README.md                          # Project overview and setup guide
```

### Files and folders created automatically

The following are generated when the application starts for the first time. They are intentionally not included as empty folders or machine-specific prebuilt files in this ZIP.

```text
.venv/                                  # Your local Python virtual environment
member_01_backend/database/laptops.db   # SQLite database created from the CSV
member_03_ml/artifacts/
    laptop_price_model.joblib           # Trained model saved by Joblib
    model_metrics.json                  # Model evaluation results
```

The virtual environment is created separately on each computer. The SQLite database and model artifacts are recreated from the included source dataset and Python code.

## Team Responsibilities

| Member | Name | Main responsibility |
|---|---|---|
| Member 1 | Sneha Joshi | Flask backend, REST APIs, SQLite database and backend integration |
| Member 2 | Disha Bist | HTML, CSS, JavaScript and frontend integration |
| Member 3 | Kajal Aithani | Dataset preparation, ML training, model evaluation and prediction logic |
| Member 4 | Neha Nagarkoti | Team coordination, project documentation, API guide and testing checklist |

The folder structure records the intended areas of ownership. It does not by itself prove which person personally wrote or tested each component.

---

## How to Run the Project on Windows (PowerShell)

Follow these steps in order. The commands below assume that you extracted the ZIP to your Desktop. If you extracted it somewhere else, open PowerShell in that extracted **Laptop Price Prediction** folder instead.

### Step 1 — Open the project folder in PowerShell

```powershell
cd "$HOME\Desktop\Laptop Price Prediction"
```

Make sure that the terminal is inside the actual project root. Run:

```powershell
dir
```

You should see these items in the output:

```text
member_01_backend
member_02_frontend
member_03_ml
member_04_coordination
tests
requirements.txt
run.py
README.md
```

**Important:** Run the installation and start commands from this folder—the folder that contains `requirements.txt` and `run.py`. If PowerShell says that `requirements.txt` cannot be found, you are probably in the parent folder. Use `cd` to enter the folder that contains the file, then run `dir` again.

### Step 2 — Check the installed Python versions

Python 3.11 is recommended for this project. Check the versions detected by the Windows Python Launcher:

```powershell
py --list
```

If Python 3.11 is listed with the normal `3.11` tag, create the environment with:

```powershell
py -3.11 -m venv .venv
```

**Special command for the computer used during project setup:** its Python Launcher listed Python 3.11.16 as `Astral/CPython3.11.16`. On that computer, the working command is:

```powershell
py -V:Astral/CPython3.11.16 -m venv .venv
```

Use the command that matches the entry shown by `py --list`. Do not run both commands. If neither Python 3.11 command works, install/register Python 3.11 first, then repeat this step.

### Step 3 — Activate the virtual environment

```powershell
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks script activation, allow scripts for this terminal session only and activate again:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

When activation succeeds, `(.venv)` appears at the beginning of the PowerShell prompt.

### Step 4 — Verify Python

```powershell
python --version
```

The expected version is Python 3.11.x (for the setup computer, Python 3.11.16).

### Step 5 — Upgrade pip and install project dependencies

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

Wait until the installation finishes successfully. An internet connection is required to download packages the first time.

### Step 6 — Start the project

```powershell
python run.py
```

On first startup, the application automatically:

1. Creates the SQLite database folder and `laptops.db` file.
2. Imports laptop records from `member_01_backend/laptops_data.csv` into SQLite.
3. Trains the Extra Trees regression model if the saved model is not present.
4. Saves the trained model and evaluation metrics in `member_03_ml/artifacts/`.
5. Starts the Flask web server on port `5000`.

### Step 7 — Open the website

Open this address in your browser:

```text
http://127.0.0.1:5000
```

Keep the PowerShell window open while using the website. To stop the server, return to PowerShell and press **Ctrl + C**.

### Step 8 — Run the automated tests (optional)

Stop the running server with Ctrl + C, keep the virtual environment activated, and run:

```powershell
python -m unittest discover -s tests -v
```

The tests check the health endpoint, laptop catalogue, valid and invalid prediction requests, recommendations and ML model operations.

### If you do not want to activate the virtual environment

You can run the environment's Python executable directly from the project root:

```powershell
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe run.py
```

### Common Windows Issues

| Problem | What to do |
|---|---|
| `No suitable Python runtime found` | Run `py --list` and use the exact Python 3.11 launcher tag shown there. The setup computer uses `py -V:Astral/CPython3.11.16 -m venv .venv`. |
| `requirements.txt` cannot be found | Run `dir`. Use `cd` to enter the folder that contains both `requirements.txt` and `run.py`. |
| `Activate.ps1` is blocked | Run `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass`, then activate again. |
| `ModuleNotFoundError` appears | Check that `(.venv)` is visible, then run `python -m pip install -r requirements.txt` again. |
| Port 5000 is already in use | Close the other application using port 5000, then run `python run.py` again. |

---

## Run on macOS / Linux

From the project root, run:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python run.py
```

Then open `http://127.0.0.1:5000` in a browser.

---

## API Overview

Base URL: `http://127.0.0.1:5000`

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/api/health` | Checks whether the Flask API is running |
| GET | `/api/laptops` | Returns laptop records from SQLite |
| GET | `/api/model-info` | Returns training record count and saved evaluation metrics |
| POST | `/api/predict-price` | Validates specifications and returns an estimated price |
| POST | `/api/recommend` | Returns laptops matching the budget and filters |

See `member_04_coordination/documentation/API_DOCUMENTATION.md` for request examples and details.

## Dataset and Model Limitations

The supplied `laptops_data.csv` contains only **12 laptop records**. The model is implemented and trained using this sample, but its predictions are experimental and should not be treated as reliable market prices. The dataset is too small to establish dependable real-world prediction accuracy.

The current model uses five features: brand, processor family, RAM, storage capacity and screen size. GPU, operating system, product type, weight and resolution are collected/displayed by the frontend but are not model features because those columns are not available in the supplied dataset.

The recommendation feature searches only the laptop records in the supplied local catalogue. It does not fetch live product listings or prices from Amazon, Flipkart or another third-party service.

For a stronger model, replace or extend the source dataset with a larger, representative dataset whose use is permitted and whose prices and specifications have been verified. Then retrain the model and record the new evaluation metrics.
