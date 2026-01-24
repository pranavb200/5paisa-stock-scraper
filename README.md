# 📈 5Paisa Stock Scraper

[![Python Version](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![Playwright](https://img.shields.io/badge/playwright-v1.40+-green.svg)](https://playwright.dev/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Maintenance](https://img.shields.io/badge/Maintained%3F-yes-green.svg)](https://github.com/pranavb200/5paisa-stock-scraper/graphs/commit-activity)
[![GitHub Issues](https://img.shields.io/github/issues/pranavb200/5paisa-stock-scraper.svg)](https://github.com/pranavb200/5paisa-stock-scraper/issues)

An automated, high-performance web scraper designed to extract the complete stock directory from 5Paisa. This tool bypasses dynamic loading challenges using Playwright to capture company names and logo URLs, exporting them into a clean, normalized Excel format.

---

## 📖 Table of Contents
- [Project Overview](#-project-overview)
- [Key Features](#-key-features)
- [Tech Stack](#-tech-stack)
- [Installation & Setup](#-installation--setup)
- [Usage](#-usage)
- [Project Structure](#-project-structure)
- [Screenshots & Demo](#-screenshots--demo)
- [Contributing](#-contributing)
- [License](#-license)
- [Contact](#-contact)

---

## 📝 Project Overview

Extracting stock data manually from modern financial portals is often difficult due to infinite scrolling and dynamically rendered content. The **5Paisa Stock Scraper** solves this by:
- Automating the navigation of the [5Paisa Stocks Directory](https://www.5paisa.com/stocks/all).
- Handling **infinite scroll** and **lazy-loaded images**.
- Normalizing raw web data into a structured `.xlsx` format for financial analysis, portfolio tracking, or database seeding.

---

## ✨ Key Features

- [x] 🖱️ **Automated Scrolling:** Expertly handles dynamic content loading to ensure no stock is missed.
- [x] 🖼️ **Logo Extraction:** Captures the direct CDN URLs for company logos.
- [x] 🧹 **Data Normalization:** Cleans and formats company names for consistency.
- [x] 📊 **Excel Integration:** Directly exports to `.xlsx` using Pandas and Openpyxl.
- [x] ⚡ **Headless Execution:** Runs efficiently in the background without opening a browser window (optional).
- [x] 🛡️ **Robust Parsing:** Built-in selectors to handle 5Paisa’s specific DOM structure.

---

## 🛠 Tech Stack

### Languages & Core Libraries
| Technology | Description |
| :--- | :--- |
| **Python** | The core programming language. |
| **Playwright** | Browser automation and dynamic content rendering. |
| **Pandas** | High-performance data manipulation and cleaning. |
| **Openpyxl** | Engine for reading/writing Excel 2010 xlsx/xlsm files. |

### Visual Stack
<p align="left">
  <img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/python/python-original.svg" width="40" height="40" alt="Python" />
  &nbsp;&nbsp;
  <img src="https://playwright.dev/img/playwright-logo.svg" width="40" height="40" alt="Playwright" />
  &nbsp;&nbsp;
  <img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/pandas/pandas-original.svg" width="40" height="40" alt="Pandas" />
</p>

---

## 🚀 Installation & Setup

### Prerequisites
- Python 3.8 or higher installed.
- Pip (Python package manager).

### Steps

1. **Clone the Repository**
   ```bash
   git clone https://github.com/pranavb200/5paisa-stock-scraper.git
   cd 5paisa-stock-scraper
   ```

2. **Create a Virtual Environment (Optional but Recommended)**
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Install Playwright Browsers**
   ```bash
   playwright install chromium
   ```

---

## 💻 Usage

To start the scraping process, simply run the main script:

```bash
python run_scraper.py
```

### What happens next?
1. The script launches a Chromium instance.
2. It navigates to the 5Paisa all-stocks directory.
3. It begins scrolling and identifying the table elements.
4. Once completed, it generates an Excel file named `all_stock_script_Nov11_2025.xlsx` (or similar timestamped filename) in the root directory.

---

## 📂 Project Structure

```text
5paisa-stock-scraper/
│
├── run_scraper.py         # Main execution script containing Playwright logic
├── requirements.txt       # Project dependencies (Pandas, Playwright, etc.)
├── README.md              # Project documentation
└── all_stock_script_...xlsx # Generated output data (example file)
```

- **`run_scraper.py`**: The heart of the project. It contains the browser context logic, the scrolling loop, and the data parsing functions.
- **`requirements.txt`**: Lists all Python libraries required to run the project.
- **`all_stock_script_Nov11_2025.xlsx`**: An example of the output you can expect (Company Name, Logo URL).

---

## 📸 Screenshots & Demo

### Scraper in Action
<!-- Placeholder for an animated GIF or Screenshot -->
![Scraper Demo Placeholder](https://via.placeholder.com/800x400?text=Scraper+Execution+Demonstration+GIF)
*Example: Playwright navigating the 5Paisa directory and scrolling through stock lists.*

### Output Example
| Company Name | Logo URL |
| :--- | :--- |
| Reliance Industries | https://img.5paisa.com/logos/RELIANCE.png |
| HDFC Bank | https://img.5paisa.com/logos/HDFCBANK.png |

---

## 🤝 Contributing

Contributions make the open-source community an amazing place to learn, inspire, and create. Any contributions you make are **greatly appreciated**.

1. Fork the Project.
2. Create your Feature Branch (`git checkout -b feature/AmazingFeature`).
3. Commit your Changes (`git commit -m 'Add some AmazingFeature'`).
4. Push to the Branch (`git push origin feature/AmazingFeature`).
5. Open a Pull Request.

---

## ⚖️ License

Distributed under the **MIT License**. See `LICENSE` for more information. (If a license file is not yet present, MIT is the standard recommendation for this project).

---

## 📧 Contact & Support

**Pranav B** - [@pranavb200](https://github.com/pranavb200)

*   **Project Link:** [https://github.com/pranavb200/5paisa-stock-scraper](https://github.com/pranavb200/5paisa-stock-scraper)
*   **Report a Bug:** [Issues Page](https://github.com/pranavb200/5paisa-stock-scraper/issues)

---

## 🌟 Acknowledgements

- [5Paisa](https://www.5paisa.com/) for providing the stock directory.
- [Playwright Community](https://playwright.dev/) for the amazing automation framework.
- [Shields.io](https://shields.io/) for the badges.

---
<p align="center">
  Made with ❤️ by Pranav B
</p>
