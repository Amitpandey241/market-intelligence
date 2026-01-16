
# 📊 Market Intelligence Pipeline (Nitter-based)

## Overview

This project implements a **market intelligence pipeline** that collects public sentiment data related to Indian stock market hashtags, processes the data, generates a signal, and exposes the result via a REST API.

The system **does not use Twitter’s official API** and **does not require login**.
Instead, it scrapes **publicly available Twitter content through Nitter**, a read-only alternative frontend.

This approach ensures:

* No authentication
* No rate-limited paid APIs
* Stable, reproducible scraping

---

## 🏗️ Architecture Overview

```
Scraper (Nitter)
      ↓
Processing (clean + deduplicate)
      ↓
Storage (Parquet)
      ↓
Analysis (TF-IDF based signal)
      ↓
Flask REST API
```

---

## 🔧 Tech Stack

* **Python 3.10**
* **Flask + Flask-RESTful**
* **Requests + BeautifulSoup** (scraping)
* **Pandas + PyArrow** (Parquet storage)
* **Scikit-learn** (vectorization)
* **APScheduler** (pipeline scheduling)

---

## 📁 Project Structure

```
market-intelligence/
│
├── app/
│   ├── api/              # REST API routes
│   ├── scraper/          # Nitter-based scraper
│   ├── processing/       # Cleaning & deduplication
│   ├── analysis/         # Signal generation
│   ├── utils/            # Config & logging
│   ├── pipeline.py       # End-to-end pipeline
│   └── scheduler.py      # Periodic execution
│
├── data/                 # Generated data (ignored by Git)
│
├── run.py                # Application entry point
├── requirements.txt
└── README.md
```

---

## 🕸️ Scraping Strategy (Important)

* Scraping is done via **Nitter mirrors**
* No login or authentication required
* Only **public tweets** are accessed
* Multiple mirrors are used to improve reliability

### Why Nitter?

* Avoids Twitter/X bot detection
* No Selenium or browser automation
* Faster and more stable for assignments
* Ethically safer for read-only data access

---

## 🔁 Pipeline Flow

1. Scrape tweets for predefined hashtags:

   * `#nifty50`
   * `#sensex`
   * `#banknifty`
   * `#intraday`
2. Clean text and remove duplicates
3. Store processed tweets in **Parquet**
4. Generate a sentiment-based signal
5. Save latest signal as JSON
6. Serve signal via REST API

If scraping fails (e.g., mirrors unavailable), the pipeline **fails gracefully** without crashing the API.

---

## 🚀 How to Run the Application

### 1️⃣ Create and activate virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 2️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

### 3️⃣ Run the application

```bash
python run.py
```

This will:

* Start the Flask API
* Start the background scheduler

---

## ▶️ Run Pipeline Manually (Recommended First Time)

```bash
python -c "from app.pipeline import run_pipeline; run_pipeline()"
```

---

## 🌐 API Endpoints

### Health Check

```
GET /health
```

Response:

```json
{ "status": "running" }
```

---

### Get Latest Signal

```
GET /signal
```

Response:

```json
{
  "instrument": "NIFTY50",
  "signal": 0.63,
  "confidence": 0.78,
  "timestamp": "2026-01-16T10:30:00"
}
```

---

## 🧾 Data Storage

* Tweets are stored as **Parquet files**
* Location: `data/processed/`
* The `data/` directory is **excluded from Git**

Reason:

> Data is generated at runtime and should not be version-controlled.

---

## 📈 Signal Logic (High Level)

* Text is vectorized using **TF-IDF**
* Aggregate sentiment score is computed
* Signal is normalized to `[0, 1]`
* Confidence is derived from data volume & variance

---

## ⚠️ Limitations

* Nitter mirrors may be temporarily unavailable
* Scraping is best-effort
* Signal is heuristic (not financial advice)

---

## 🧠 Design Decisions

* **Nitter over Twitter login** for stability
* **Graceful pipeline failure** instead of hard crashes
* **Parquet** for efficient analytics storage
* **Scheduler + API separation** for scalability

---

## 📌 Notes

This project is designed for **educational and assignment purposes only**.
It does not interact with private data or paid APIs.

---

## ✅ Future Improvements

* Mirror health checks
* Fallback to cached data
* Advanced NLP sentiment models
* Monitoring & metrics

---

## 👤 Author

**Amit Pandey**

---
