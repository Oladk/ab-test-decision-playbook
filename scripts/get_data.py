"""Download the Cookie Cats A/B test export from Kaggle into data/raw/.

Needs a Kaggle account and an API token (see https://www.kaggle.com/docs/api).
"""
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
RAW.mkdir(parents=True, exist_ok=True)

if (RAW / "cookie_cats.csv").exists():
    print("cookie_cats.csv already present, nothing to do.")
else:
    subprocess.run(
        [sys.executable, "-m", "kaggle", "datasets", "download", "yufengsui/mobile-games-ab-testing",
         "-p", str(RAW), "--unzip"],
        check=True,
    )
    print("Downloaded to", RAW)
