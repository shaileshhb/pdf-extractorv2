from llm.gemini import run_gemini_chain
from schema.models import ProfitAndLoss
from utils.page import get_page_text

def get_profit_and_loss(doc, page_range: list[int]) -> ProfitAndLoss:
  page_text = get_page_text(doc, page_range)
  return run_gemini_chain(page_text, ProfitAndLoss)