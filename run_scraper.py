import os
import time
import logging
import pandas as pd
from playwright.sync_api import sync_playwright

logging.basicConfig(
    level=logging.INFO,
    format='[%(asctime)s] %(levelname)s: %(message)s'
)
logger = logging.getLogger("5paisa")


def normalize(name: str):
    import re
    name = name.lower()
    name = re.sub(r"[^a-z0-9\s]", " ", name)
    name = re.sub(r"\s+", " ", name)
    return name.strip()


def run_scraper():

    url = "https://www.5paisa.com/stocks/all"
    output_file = "all_stock_script_Nov11_2025.xlsx"

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        logger.info("Opening page...")
        page.goto(url, wait_until="domcontentloaded", timeout=120000)
        time.sleep(5)

        logger.info("Scrolling page to load full table...")
        last = 0
        stagnation = 0

        while True:
            page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
            time.sleep(1.5)
            new = page.evaluate("document.body.scrollHeight")

            if new == last:
                stagnation += 1
                if stagnation > 4:
                    break
            else:
                stagnation = 0

            last = new

        logger.info("Page fully loaded. Extracting table rows...")

        # Select all table rows inside the stock directory table
        rows = page.query_selector_all("table tbody tr")

        logger.info(f"Found {len(rows)} rows in table.")

        if len(rows) == 0:
            logger.error("No table rows found — structure mismatch.")
            return

        results = []
        seen = set()

        for r in rows:
            # Company column is first <td>
            cols = r.query_selector_all("td")
            if not cols or len(cols) < 1:
                continue

            first_col = cols[0]

            # extract company name
            name = first_col.inner_text().strip()

            # extract logo inside <img> if exists
            img = first_col.query_selector("img")
            logo = img.get_attribute("src") if img else ""

            key = normalize(name)
            if key in seen or name == "":
                continue

            seen.add(key)

            results.append({
                "company_name": name,
                "logo_url": logo,
                "notes": ""
            })

        logger.info(f"Extracted {len(results)} companies")

        if not results:
            logger.error("No valid rows extracted.")
            return

        df = pd.DataFrame(results)
        df.insert(0, "serial_no", range(1, len(df) + 1))
        df.to_excel(output_file, index=False)

        logger.info(f"Excel saved: {os.path.abspath(output_file)}")

        browser.close()


if __name__ == "__main__":
    run_scraper()
