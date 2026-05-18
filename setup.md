# Setup Guide — Financial Document Parser

## 1. Create the virtual environment

```bash
# Navigate to the project folder
cd docparser_project

# Create venv
python3 -m venv venv

# Activate it
# On Mac/Linux:
source venv/bin/activate
# On Windows:
# venv\Scripts\activate

# You should see (venv) in your terminal prompt now
```

## 2. Install dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

**What's being installed and why:**

| Package | Size | Purpose |
|---|---|---|
| `paddlepaddle` | ~200MB | The ML framework (like PyTorch/TensorFlow but from Baidu). PP-Structure's models run on this. |
| `paddleocr` | ~50MB | The OCR library. Contains PP-Structure, text detection, text recognition models. |
| `paddlex[ocr]` | ~100MB | Extended PaddleX toolkit with OCR-specific model runners. Required by PaddleOCR v3.4+. |
| `PyMuPDF` | ~30MB | Renders PDF pages to images. Fast and reliable. |
| `Pillow` | ~10MB | Image manipulation. Used internally by PaddleOCR. |
| `pdfplumber` | ~5MB | Digital PDF text extraction. Useful as a complementary tool. |

**First-run model download:** When you run the script for the first time,
PaddleOCR will download pre-trained model weights (~500MB total). These are
cached in `~/.paddleocr/` and reused on subsequent runs.

## 3. Run the parser

```bash
# Process specific pages (recommended to start with)
python parse_document.py /path/to/annual_report.pdf --pages 5 6 7

# Process a range of pages
python parse_document.py report.pdf --pages 10-15

# Process all pages (can be slow for large reports)
python parse_document.py report.pdf

# Use lower DPI for faster processing (trades accuracy for speed)
python parse_document.py report.pdf --pages 3 --dpi 150
```

## 4. What to expect

The first run will:
1. Download models (~1-2 minutes depending on connection)
2. Load models into memory (~10-20 seconds)
3. Process each page (~5-15 seconds per page at 300 DPI)

Output will look something like:
```
  PAGE 5 — 3 region(s) detected

  ┌─ Region 1: [TITLE]
  │  STANDALONE BALANCE SHEET AS AT 31ST MARCH 2024
  └──────────────────────────────────────────────

  ┌─ Region 2: [TABLE]
  │  Rows: 15, Cols: 4
  │
  │  +----------------+------+---------+---------+
  │  | Particulars    | Note | 2024    | 2023    |
  │  +----------------+------+---------+---------+
  │  | ASSETS         |      |         |         |
  │  | Non-Current    |      |         |         |
  │  | Property       | 3    | 12,450  | 11,200  |
  │  ...
  └──────────────────────────────────────────────
```

## 5. Troubleshooting

**"No module named paddleocr"**
→ Make sure your venv is activated: `source venv/bin/activate`

**"ImportError: cannot import name 'PPStructure'"**
→ You have PaddleOCR v3.4+ which uses `PPStructureV3`. The script handles
  this automatically. If it doesn't, update the script or run:
  `pip install paddleocr==2.7.0` for the older API.

**Very slow processing**
→ Use `--dpi 150` for faster (but less accurate) results.
→ Financial documents work best at 300 DPI but 150 is fine for testing.

**Model download fails**
→ PaddleOCR downloads from HuggingFace/ModelScope/Baidu.
→ If behind a firewall, you may need to set proxy:
  `export HTTPS_PROXY=http://your-proxy:port`

**Poor table detection on borderless tables**
→ This is a known limitation. We'll address this in the next iteration
  by adding Table Transformer as a fallback.