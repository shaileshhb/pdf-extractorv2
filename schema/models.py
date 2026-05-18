"""
Pydantic schemas for structured financial statement extraction.

Models are defined in dependency order so each schema can reference
previously defined ones without forward-reference strings.
"""

from __future__ import annotations
from typing import List, Optional, Union
from pydantic import BaseModel, Field


# ─────────────────────────────────────────────────────────────
# Shared / nested models
# ─────────────────────────────────────────────────────────────

class Auditor(BaseModel):
    """Details of the statutory auditor who signed the report."""

    name: str = Field(description="Full name or firm name of the auditor.")
    registration_no: str = Field(description="Auditor's ICAI or equivalent registration number.")


class Signatory(BaseModel):
    """A management representative who signed the financial statements."""

    role: str = Field(description="Designation of the signatory, e.g. 'Managing Director'.")
    name: str = Field(description="Full name of the signatory.")


class ReportInfo(BaseModel):
    """Header / metadata common to all financial statement types."""

    type: str = Field(
        description="Statement type, e.g. 'Balance Sheet', 'Profit and Loss', 'Cash Flow Statement'."
    )
    company_name: Optional[str] = Field(
        default="",
        description="Legal name of the reporting company.",
    )
    report_date: str = Field(description="Reporting date or period end date, e.g. 'March 31, 2024'.")
    currency: str = Field(description="Currency of all monetary values, e.g. 'INR', 'USD'.")
    unit: str = Field(
        description="Unit of monetary values, e.g. 'Lakhs', 'Crores', 'Millions'."
    )
    auditor: Optional[Auditor] = Field(
        default=None,
        description="Auditor details if present in the document.",
    )
    management_signatories: List[Signatory] = Field(
        default_factory=list,
        description="List of management signatories listed on the statement.",
    )
    location: Optional[str] = Field(
        default="",
        description="Place of signing, e.g. 'Mumbai'.",
    )
    date_signed: Optional[str] = Field(
        default="",
        description="Date on which the statement was signed.",
    )


class LineItem(BaseModel):
    """A single line item in a financial statement, optionally with child rows.

    The recursive `sub_items` field models indented groups such as
    'Current Assets → Inventories → Raw Materials'.
    """

    name: str = Field(description="Label of the line item as it appears in the statement.")
    values: Optional[List[Optional[Union[float, str]]]] = Field(
        default=None,
        description=(
            "Monetary values corresponding to each comparative period in "
            "date_comparative order. Use null for a missing value. "
            "Preserve the original number; do not round or convert units."
        ),
    )
    note: Optional[Union[int, float, str]] = Field(
        default=None,
        description="Note/schedule reference number printed next to the line item, if any.",
    )
    sub_items: Optional[List[LineItem]] = Field(
        default=None,
        description="Child line items that are indented under this row in the source document.",
    )


# Required by Pydantic v2 to resolve the self-referential `sub_items` annotation.
LineItem.model_rebuild()


class CFLineItem(BaseModel):
    """A single line item in a Cash Flow Statement."""

    item: str = Field(description="Label of the cash flow line item.")
    note: Optional[str] = Field(
        default=None,
        description="Note/schedule reference number printed next to the item, if any.",
    )
    values: List[Optional[float]] = Field(
        description=(
            "Monetary values corresponding to each comparative period in "
            "date_comparative order. Use null for a missing value."
        )
    )


class EarningsPerShare(BaseModel):
    """Earnings per share figures reported at the bottom of a P&L statement."""

    basic: float = Field(description="Basic earnings per share.")
    diluted: Optional[float] = Field(
        default=None,
        description="Diluted earnings per share. Use null if not reported.",
    )


# ─────────────────────────────────────────────────────────────
# Statement-level models
# ─────────────────────────────────────────────────────────────


class BalanceSheet(BaseModel):
    """Structured representation of a Balance Sheet (Statement of Financial Position)."""

    date_comparative: List[str] = Field(
        description=(
            "Ordered list of period-end dates for which values are reported, "
            "e.g. ['March 31, 2024', 'March 31, 2023']."
        )
    )
    report: Optional[ReportInfo] = Field(
        default=None,
        description="Header metadata extracted from the statement.",
    )
    non_current_assets: List[LineItem] = Field(
        description="All line items listed under Non-Current Assets."
    )
    current_assets: List[LineItem] = Field(
        description="All line items listed under Current Assets."
    )
    equity: List[LineItem] = Field(
        description="All line items listed under Equity (Share Capital, Reserves, etc.)."
    )
    non_current_liabilities: List[LineItem] = Field(
        description="All line items listed under Non-Current Liabilities."
    )
    current_liabilities: List[LineItem] = Field(
        description="All line items listed under Current Liabilities."
    )


class ProfitAndLoss(BaseModel):
    """Structured representation of a Profit & Loss (Income) Statement."""

    date_comparative: List[str] = Field(
        description=(
            "Ordered list of period-end dates for which values are reported, "
            "e.g. ['March 31, 2024', 'March 31, 2023']."
        )
    )
    report: Optional[ReportInfo] = Field(
        default=None,
        description="Header metadata extracted from the statement.",
    )
    income: List[LineItem] = Field(
        description="All revenue and other income line items."
    )
    expenses: List[LineItem] = Field(
        description="All expense line items including cost of materials, employee benefits, etc."
    )
    profit_before_tax: List[float] = Field(
        description="Profit Before Tax values in date_comparative order."
    )
    tax_expense: List[float] = Field(
        description="Total Tax Expense values in date_comparative order."
    )
    profit_for_the_year: List[float] = Field(
        description="Net Profit for the Year values in date_comparative order."
    )
    earnings_per_share: EarningsPerShare = Field(
        description="Basic and diluted EPS for the current period."
    )


class CashFlowStatement(BaseModel):
    """Structured representation of a Cash Flow Statement."""

    date_comparative: List[str] = Field(
        description=(
            "Ordered list of period-end dates for which values are reported, "
            "e.g. ['March 31, 2024', 'March 31, 2023']."
        )
    )
    report: Optional[ReportInfo] = Field(
        default=None,
        description="Header metadata extracted from the statement.",
    )
    operating_activities: List[CFLineItem] = Field(
        description="All line items under Cash Flow from Operating Activities."
    )
    investing_activities: List[CFLineItem] = Field(
        description="All line items under Cash Flow from Investing Activities."
    )
    financing_activities: Optional[List[CFLineItem]] = Field(
        default=None,
        description="All line items under Cash Flow from Financing Activities.",
    )
    net_increase_decrease_in_cash: Optional[List[Optional[float]]] = Field(
        default=None,
        description="Net increase or decrease in cash and cash equivalents in date_comparative order.",
    )
    beginning_cash_balance: Optional[List[Optional[float]]] = Field(
        default=None,
        description="Opening cash balance at the start of each period in date_comparative order.",
    )
    ending_cash_balance: Optional[List[Optional[float]]] = Field(
        default=None,
        description="Closing cash balance at the end of each period in date_comparative order.",
    )
