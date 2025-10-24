from pypdf import PdfReader
import json
from pathlib import Path

# Resolve data directory relative to this module, regardless of CWD
BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"

# Defaults in case files are missing or unreadable
linkedin: str = "LinkedIn profile not available"
summary: str = ""
style: str = ""
facts: dict = {"full_name": "Unknown", "name": "Unknown"}

# Read LinkedIn PDF (best-effort)
try:
    pdf_path = DATA_DIR / "linkedin.pdf"
    if pdf_path.exists():
        reader = PdfReader(str(pdf_path))
        extracted = []
        for page in reader.pages:
            text = page.extract_text()
            if text:
                extracted.append(text)
        if extracted:
            linkedin = "".join(extracted)
except Exception:
    # Keep default fallback if any issue occurs
    pass

# Read other data files with graceful fallbacks
try:
    summary_path = DATA_DIR / "summary.txt"
    if summary_path.exists():
        summary = summary_path.read_text(encoding="utf-8")
except Exception:
    pass

try:
    style_path = DATA_DIR / "style.txt"
    if style_path.exists():
        style = style_path.read_text(encoding="utf-8")
except Exception:
    pass

try:
    facts_path = DATA_DIR / "facts.json"
    if facts_path.exists():
        facts = json.loads(facts_path.read_text(encoding="utf-8"))
except Exception:
    pass