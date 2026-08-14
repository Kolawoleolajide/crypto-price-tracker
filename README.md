# 💰 Crypto Price Tracker

A Python automation project that fetches **live cryptocurrency prices** from the **CoinGecko API**, displays them in the terminal, and stores historical price data in **JSON** and **CSV** formats for future analysis and Power BI reporting.

---

## 🚀 Features

* Fetches live prices for:

  * **Bitcoin**
  * **Ethereum**
  * **Solana**
* Displays prices in the terminal
* Adds timestamps to each data collection
* Saves the latest data to **JSON**
* Appends historical records to **CSV**
* Supports repeated runs without overwriting previous data

---

## 🛠️ Technologies Used

* **Python**
* **requests**
* **json**
* **csv**
* **datetime**
* **os**
* **Virtual Environment (`venv`)**

---

## 📁 Project Structure

```text
crypto_price_tracker/
├── .venv/
├── .gitignore
├── README.md
├── requirements.txt
├── crypto_tracker.py
├── crypto_prices.json
└── crypto_price_history.csv
```

---

## ⚙️ Installation

Clone the repository and create a virtual environment:

```powershell
git clone https://github.com/yourusername/crypto-price-tracker.git
cd crypto-price-tracker

py -m venv .venv
.\.venv\Scripts\Activate.ps1

pip install -r requirements.txt
```

---

## ▶️ Usage

Run the tracker:

```powershell
py crypto_tracker.py
```

---

## 📊 Example Output

```text
===== Live Crypto Prices =====
Updated: 2026-08-10 00:16:13

Bitcoin: $64976
Ethereum: $1916.36
Solana: $76.65
```

---

## 📂 Output Files

### `crypto_prices.json`

Stores the latest API response in structured JSON format.

### `crypto_price_history.csv`

Stores historical price records for every execution:

```csv
timestamp,coin,price_usd
2026-08-10 00:16:13,Bitcoin,64976
2026-08-10 00:16:13,Ethereum,1916.36
2026-08-10 00:16:13,Solana,76.65
```

---

## 📈 Future Improvements

* Add more cryptocurrencies
* Track price changes over time
* Schedule automatic hourly updates
* Send price alerts when a target is reached
* Build a Power BI dashboard for trend analysis

---

## 👨‍💻 Author

**Kolawole Olajide**

* Data Analyst
* Python Automation Learner
* AI Automation Bootcamp Student

---

## 📌 Project Purpose

This project was built as part of a **Python for AI Automation Bootcamp** to demonstrate:

* API integration
* JSON parsing
* CSV automation
* timestamp handling
* historical data collection
* and preparation of real-world datasets for analytics and reporting.
