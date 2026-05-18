from llm.gemini import run_gemini_chain
from schema.models import CashFlowStatement
from utils.page import get_page_text

def get_cashflow_statement(doc, page_range: list[int]) -> CashFlowStatement:
  page_text = get_page_text(doc, page_range)
  return run_gemini_chain(page_text, CashFlowStatement)