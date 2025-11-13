
# 5Paisa Stock Scraper

A Python-based automated scraper that extracts **company names** and **logo URLs** from the  
5Paisa Stock Directory: https://www.5paisa.com/stocks/all

This scraper uses **Playwright** to load and scroll the full table, then parses all rows into a clean Excel file.

---

## 🚀 Features

- Scrapes all stocks from the 5Paisa stock directory  
- Extracts:
  - Company Name  
  - Logo URL  
- Generates a clean Excel file  
- Handles dynamic loading & scrolling  
- Normalizes company names  
- No API dependency  
- Fast and reliable  

---

## 📁 Project Structure

```
5paisa-stock-scraper/
│
├── run_scraper.py
├── requirements.txt
├── README.md  (this file)
└── all_stock_script_Nov11_2025.xlsx  (output)
```

---

## 🛠 Requirements

- Python 3.10+
- Playwright
- Pandas
- OpenPyXL

Install all requirements:

```
pip install -r requirements.txt
```

Install Playwright browsers:

```
python -m playwright install
```

---

## ▶️ How to Run

```
python run_scraper.py
```

Output file will be generated as:

```
all_stock_script_Nov11_2025.xlsx
```

---

## 📌 How It Works

1. Loads the full table from `stocks/all`
2. Scrolls until the last row is loaded
3. Reads each table row (`<tr>`)
4. Extracts:
   - Company name (text inside first `<td>`)
   - Logo URL (`<img src="...">`)
5. Deduplicates results
6. Saves into Excel

---

## 🧹 Normalization Logic
Company names are normalized using:
- Lowercasing
- Removing punctuation
- Removing extra spaces

This ensures duplicate entries are merged.

---

## 📤 Output Format

| serial_no | company_name | logo_url | notes |
|----------|--------------|----------|--------|
| 1        | ACC Ltd      | https://...png |  |

Notes field is optional and currently empty.

---

## 📜 License
This project is for educational and automation learning purposes.  
Not affiliated with 5Paisa.

---

## 👤 Author
**GitHub:** pranavb200  
This project was created with assistance from ChatGPT.
