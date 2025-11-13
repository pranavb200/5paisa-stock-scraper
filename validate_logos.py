# validate_logos.py
"""
Validate and annotate logo URLs in an existing CSV/Excel file.
- Reads input file (CSV/Excel)
- Tries HEAD then GET (httpx) for each logo_url
- Adds columns: logo_valid (True/False), logo_status (e.g., 200, 404, exception), content_type
- Writes updated Excel output (suffix _validated.xlsx)
"""

import argparse
import logging
import time
from pathlib import Path
import pandas as pd
import httpx
from tqdm import tqdm

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("validate-logos")


def check_logo(url: str, timeout=10) -> (bool, int, str):
    if not url or str(url).strip() == "":
        return False, 0, ""
    headers = {"User-Agent": "5paisa-logo-validator/1.0"}
    try:
        with httpx.Client(follow_redirects=True, timeout=timeout, headers=headers) as client:
            r = client.head(url)
            if r.status_code == 200:
                ctype = r.headers.get("content-type", "")
                return (bool(ctype and ctype.split(";")[0].startswith("image/")), r.status_code, ctype)
            # fallback GET
            r2 = client.get(url)
            ctype = r2.headers.get("content-type", "")
            return (r2.status_code == 200 and bool(ctype and ctype.split(";")[0].startswith("image/")), r2.status_code, ctype or "")
    except Exception as e:
        logger.debug(f"Exception checking {url}: {e}")
        return False, -1, str(e)


def main(input_path: str, output_path: str = None):
    input_path = Path(input_path)
    if not input_path.exists():
        logger.error(f"File not found: {input_path}")
        return
    if input_path.suffix.lower() in [".xlsx", ".xls"]:
        df = pd.read_excel(input_path)
    else:
        df = pd.read_csv(input_path)
    if "logo_url" not in df.columns:
        logger.error("Input file must contain 'logo_url' column.")
        return

    results = []
    for i, row in tqdm(df.iterrows(), total=len(df), desc="Validating logos"):
        url = row.get("logo_url", "")
        valid, status, ctype = check_logo(url)
        results.append((valid, status, ctype))
        # polite
        time.sleep(0.1)

    df["logo_valid"] = [r[0] for r in results]
    df["logo_status_code"] = [r[1] for r in results]
    df["logo_content_type"] = [r[2] for r in results]
    # Write output
    out = output_path or (str(input_path.with_suffix('')) + "_validated.xlsx")
    df.to_excel(out, index=False)
    logger.info(f"Wrote validated output to {out}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("input", help="Input Excel or CSV file path")
    parser.add_argument("--output", "-o", help="Output path (optional)")
    args = parser.parse_args()
    main(args.input, args.output)
