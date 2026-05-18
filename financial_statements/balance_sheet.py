from llm.gemini import run_gemini_chain
from schema.models import BalanceSheet
from utils.page import get_page_text

def get_balance_sheet(doc, page_range: list[int]) -> BalanceSheet:
  page_text = get_page_text(doc, page_range)
  return run_gemini_chain(page_text, BalanceSheet)