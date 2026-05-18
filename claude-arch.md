┌──────────────────┐
                          │  PDF Input        │
                          └────────┬─────────┘
                                   │
                          ┌────────▼─────────┐
                          │  PDF Type Check   │
                          │  (digital/scanned)│
                          └──┬────────────┬──┘
                             │            │
                     Digital │            │ Scanned
                             │            │
                    ┌────────▼───┐   ┌────▼────────┐
                    │ pdfplumber │   │ PaddleOCR   │
                    │ extract    │   │ OCR + Layout│
                    └────────┬───┘   └────┬────────┘
                             │            │
                          ┌──▼────────────▼──┐
                          │ Layout Analysis   │
                          │ (PP-Structure /   │
                          │  LayoutParser)    │
                          └────────┬─────────┘
                                   │
                          ┌────────▼─────────┐
                          │  Table Structure  │
                          │  Recognition      │
                          │  (Table Transformer│
                          │   / heuristics)   │
                          └────────┬─────────┘
                                   │
                          ┌────────▼─────────┐
                          │  Confidence Check │
                          └──┬────────────┬──┘
                             │            │
                 High Conf.  │            │ Low Conf.
                             │            │
                    ┌────────▼───┐   ┌────▼────────┐
                    │ Rule-based │   │ Vision LLM  │
                    │ semantic   │   │ (Claude /   │
                    │ parser     │   │  GPT-4o)    │
                    └────────┬───┘   └────┬────────┘
                             │            │
                          ┌──▼────────────▼──┐
                          │  Normalization &  │
                          │  Validation       │
                          └────────┬─────────┘
                                   │
                          ┌────────▼─────────┐
                          │  Structured Output│
                          │  (JSON / DB)      │
                          └──────────────────┘