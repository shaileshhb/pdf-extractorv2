PDF Input
  │
  ▼
[1. Page Classification] ── What kind of page is this?
  │                          (Balance sheet? P&L? Notes? Cover page?)
  │
  ▼
[2. Layout Analysis] ────── Where are the tables, paragraphs, headers,
  │                          and figures on this page?
  │
  ▼
[3. Text Extraction] ────── What characters/words are at each position?
  │                          (OCR for scanned pages, text extraction for digital)
  │
  ▼
[4. Table Detection &  ──── Given the layout regions and the text,
    Structure Recognition]   reconstruct the row/column grid of each table.
  │
  ▼
[5. Semantic Parsing] ────── Map raw cell text to meaning.
  │                          "Revenue from Operations" → revenue_operations
  │                          "(5,430)" → -5430
  │
  ▼
[6. Normalization & ──────── Standardize across companies/years.
    Validation]              Verify that Assets = Liabilities + Equity.
  │
  ▼
Structured Output (JSON / Database)