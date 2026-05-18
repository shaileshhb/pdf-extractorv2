"""
Financial Document Parser using PaddleOCR PP-Structure

HOW TO USE:
    1. Set your PDF path and page numbers in the CONFIG section below
    2. Run: python parse_document.py
    That's it.
"""

import os
import sys
import fitz  # PyMuPDF
import numpy as np
from dotenv import load_dotenv
from llm.gemini import run_gemini_chain
from schema.models import BalanceSheet
from financial_statements.balance_sheet import get_balance_sheet
from utils.page import extract_text_from_pdf

load_dotenv()

# ─────────────────────────────────────────────────────────────
# CONFIG — Change these values before running
# ─────────────────────────────────────────────────────────────

os.environ["OMP_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"
os.environ["PADDLE_PDX_DISABLE_MODEL_SOURCE_CHECK"] = "True"




# def table_recognition(img):
#     pipeline = TableRecognitionPipelineV2()
#     ocr = TableRecognitionPipelineV2(
#         use_doc_orientation_classify=True,
#         use_layout_detection=True,
#         wired_table_cells_detection_model_dir="./paddleocr/RT-DETR-L_wired_table_cell_det_infer",
#         doc_orientation_classify_model_dir="./paddleocr/PP-LCNet_x1_0_doc_ori_infer",
#         device="cpu",
#     )
#     output = pipeline.predict(img)
#     return output

# ─────────────────────────────────────────────────────────────
# MAIN
# ─────────────────────────────────────────────────────────────

def main():
    # PDF_PATH = "./docs/BOB-AR-2024.pdf"
    PDF_PATH = "./docs/Eternal_Annual_Report_2024-25.pdf"

    if not os.path.exists(PDF_PATH):
        print(f"Error: File not found: {PDF_PATH}")
        print(f"Update PDF_PATH at the top of this file.")
        sys.exit(1)

    EXTRACTION_ITEMS_LIST = [
        "standalone balance sheet", "standalone profit and loss", "standalone cash flow statement",
        "notes to the standalone financial statements"
        "consolidated balance sheet", "consolidated profit and loss", "consolidated cash flow statement",
        "notes to the consolidated financial statements"
    ]

    doc = fitz.open(PDF_PATH)
    total_pages = len(doc)
    PAGES = [296, 297]
    # PAGES = [167]
    
    page_text = extract_text_from_pdf(PDF_PATH, PAGES)
    print(f"\npage_text: {page_text}")

    # balance_sheet = get_balance_sheet(doc, PAGES)
    # print("-"*100)
    # print(balance_sheet.model_dump_json(indent=2))

    print(f"\nPDF: {PDF_PATH}")
    print(f"Total pages: {total_pages}")
    print(f"Processing pages: {PAGES}")


if __name__ == "__main__":
    main()