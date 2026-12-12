# Enhanced Expense Tracker (Version 2.0)

An upgraded, machine-learning-assisted personal expense tracking and analytics web application built with **Streamlit**, **SQLite**, **Pandas**, **Matplotlib**, and **Scikit-Learn**.

This repository (`Enhanced_Expense_Tracker`) builds upon the Version 1.0 baseline (`Expense-Tracker-main`) by adding automated expense category suggestions, monthly spending trend forecasting, budget threshold monitoring, statistical anomaly detection, demo data seeding, automated `pytest` coverage, and GitHub Actions CI.

Original software repository: https://github.com/TanyaNtombi/Expense-Tracker 
---

## Application Screenshots (Version 2.0)

### Personal Expense Dashboard & Smart Entry
![Personal Expense Dashboard](assets/dashboard.png)

### Expense History & CSV Export
![Expense History](assets/expense-history.png)

### Category Spending Breakdown
![Category Analytics](assets/analytics.png)

### Intelligent Spending Analysis (Forecast, Budget & Anomaly Detection)
![Intelligent Spending Analysis](assets/intelligent-analysis.png)

---

## Key Enhancements in Version 2.0

* **Automated Category Suggestion (`intelligence.py` & `app.py`)**
  * Uses a `TfidfVectorizer` + `LogisticRegression` pipeline trained across 8 spending categories (`Food`, `Transport`, `Shopping`, `Entertainment`, `Bills`, `Healthcare`, `Education`, `Other`).
  * Displays real-time category suggestions and model confidence scores beneath the expense description field prior to manual confirmation and saving.
  * Handles unseen or out-of-vocabulary descriptions safely by defaulting to `Other` (`0.00` confidence) and enforces positive expense validation (`amount > 0`).
* **Monthly Expense Forecasting & Budget Monitoring (`intelligence.py`)**
  * Aggregates completed historical months (`month < current month`) into a continuous monthly series (`monthly_series`).
  * Trains a `LinearRegression` trend model (requires at least 6 completed months) to forecast current-month spending (`forecast`) and evaluates rolling walk-forward error (`MAE`, `RMSE`) against a naive previous-month baseline (`baseline_mae`).
  * Compares predicted spending against a configurable monthly budget (`budget_status`, default `R 3000.00`) to indicate `Within budget` or `Over budget`.
* **Unusual Expense / Anomaly Detection (`intelligence.py`)**
  * Applies `IsolationForest(contamination=0.1, random_state=42)` on log-transformed (`np.log1p`) transaction amounts (once 10 or more records exist) to flag statistical outliers for manual review.
* **Synthetic Holdout Evaluation & UI Transparency**
  * Evaluates classifier generalization on held-out synthetic examples (`93.75%` accuracy across 16 holdout samples) and surfaces an explicit non-real-world validation notice in the interface.
* **Idempotent Demo Data Seeder (`seed_demo.py`)**
  * Populates 12 months of historical recurring expenses (`Food`, `Bills`, `Transport`) plus a high-value `Shopping` transaction (`4500`) only when the SQLite database is empty, preserving existing user data.
* **Automated Testing, Coverage & CI (`test_intelligence.py`, `.github/workflows/tests.yml`)**
  * Includes 8 unit and integration tests covering classification, edge cases, forecasting accuracy vs. baseline, budget thresholds, anomaly detection, and SQLite database CRUD integration.
  * Configured with `pytest-cov` (`96%` coverage on `intelligence.py`, `71%` combined with `database.py`) and a GitHub Actions workflow running on every `push` and `pull_request`.

---

## Project Structure

```text
Enhanced_Expense_Tracker/
├── .github/
│   └── workflows/
│       └── tests.yml              # GitHub Actions CI pipeline for automated pytest runs
├── .streamlit/
│   └── config.toml                # Streamlit theme and server configuration
├── assets/
│   ├── analytics.png              # Version 2.0 category breakdown pie chart
│   ├── dashboard.png              # Version 2.0 dashboard & smart category suggestion view
│   ├── expense-history.png        # Version 2.0 date filter & expense history table
│   └── intelligent-analysis.png   # Version 2.0 ML forecast, budget status & anomaly table
├── app.py                         # Main Streamlit application (Version 2.0 UI & ML integration)
├── charts.py                      # Matplotlib / Streamlit expense visualizations
├── database.py                    # SQLite database initialization and CRUD operations
├── intelligence.py                # ML classification, forecasting, anomaly detection & budget logic
├── metrics.json                   # Recorded synthetic classification and forecast benchmark metrics
├── README.md                      # Project documentation (Version 2.0)
├── requirements.txt               # Python dependencies
├── seed_demo.py                   # Safe demo data generator (runs only on empty database)
├── styles.py                      # Custom CSS styling for Streamlit components
├── test.py                        # Original baseline test script
├── test_intelligence.py         # Pytest unit and integration test suite for Version 2.0
├── test_results.txt               # Saved pytest + coverage execution report
└── utils.py                       # Helper formatting and validation utilities
```

---

## Installation & Setup

1. **Navigate to the project directory:**
   ```bash
   cd D:\ExpenseTracker_Coursework\Enhanced_Expense_Tracker
   ```

2. **Install required dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **(Optional) Seed demo data for immediate forecasting and anomaly previews:**
   ```bash
   python seed_demo.py
   ```
   *Note: If records already exist in the database, `seed_demo.py` leaves them unchanged.*

4. **Launch the Streamlit application:**
   ```bash
   streamlit run app.py
   ```

---

## Running Tests & Checking Coverage

Run the full test suite with coverage reporting:

```bash
pytest -v --cov=intelligence --cov=database --cov-report=term-missing test_intelligence.py
```

### Recorded Benchmark Summary (`metrics.json` & `test_results.txt`)

| Metric / Check | Recorded Value |
| :--- | :--- |
| Automated Test Suite (`test_intelligence.py`) | 8 / 8 passed |
| `intelligence.py` Test Coverage | 96% |
| Synthetic Holdout Classification Accuracy | 93.75% (16 holdout examples) |
| Synthetic Linear Forecast Prediction | 900.00 |
| Forecast Walk-Forward MAE / RMSE (3 test months) | 1.14e-13 / 1.47e-13 (vs. baseline MAE 100.00) |
