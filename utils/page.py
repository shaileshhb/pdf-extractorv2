import fitz  # PyMuPDF
import numpy as np

from pdf2image import convert_from_path, convert_from_bytes

# 150 = fast, 300 = accurate
DPI = 200

def page_to_image(page, dpi=DPI):
  zoom = dpi / 72  # 72 is default DPI
  mat = fitz.Matrix(zoom, zoom)
  pix = page.get_pixmap(matrix=mat)

  img = np.frombuffer(pix.samples, dtype=np.uint8).reshape(
    pix.height, pix.width, pix.n)
  return img


def get_page_text(doc, page_range: list[int]):
  page_text = ""
  for page in page_range:
    if page not in range(1, len(doc)+1):
      continue
    page_text += doc[page-1].get_text()
  return page_text


def extract_text_from_pdf(pdf_path: str, page_numbers: list[int]) -> dict[int, str]:
    """
    Extract text from specific pages of a PDF using PaddleOCR.

    Args:
        pdf_path: Path to the PDF file
        page_numbers: List of 1-based page numbers to extract (e.g. [1, 3, 5])

    Returns:
        Dict mapping page number -> extracted text
    """
    results = {}

    if len(page_numbers) == 1:
      page_numbers.append(page_numbers[0] + 1)

    pages = convert_from_path(pdf_path, dpi=DPI, first_page=page_numbers[0], last_page=page_numbers[1])
    for page in pages:
      print(np.array(page))
      return
    return results