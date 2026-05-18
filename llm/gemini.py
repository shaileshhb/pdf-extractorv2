import os
from pydantic import BaseModel
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.output_parsers import PydanticOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import Runnable

GEMINI_MODEL_NAME = "gemini-3-flash-preview"

_BASE_EXTRACTION_INSTRUCTIONS = """
You are a financial data extraction assistant.
Your task is to extract structured data from the provided raw financial statement text.

General rules:
- Extract only what is explicitly present in the text; do NOT infer or fabricate values.
- Preserve all numerical values exactly as they appear (same sign, same magnitude).
- For any field that is absent in the source text, use null.
- Output valid JSON that matches the schema exactly — no extra keys, no markdown fences.
""".strip()

def _build_gemini_chain(system_prompt: str, output_schema: type[BaseModel]) -> Runnable:
    """Build a reusable LCEL chain for a given financial statement type.

    Args:
        system_prompt: Domain-specific extraction instructions for the LLM.
        output_schema: The Pydantic model class that defines the expected output shape.

    Returns:
        A compiled LCEL chain: prompt | llm | parser.
    """
    parser = PydanticOutputParser(pydantic_object=output_schema)

    prompt = ChatPromptTemplate.from_messages(
        [
            ("system", system_prompt + "\n\n{format_instructions}"),
            ("human", "{text}"),
        ]
    ).partial(format_instructions=parser.get_format_instructions())

    llm = ChatGoogleGenerativeAI(
        model=GEMINI_MODEL_NAME,
        google_api_key=os.environ["GEMINI_API_KEY"],
    )

    return prompt | llm | parser


def run_gemini_chain(text: str, output_schema: type[BaseModel]) -> BaseModel:
    """Run the Gemini chain for a given text and output schema.

    Args:
        text: The text to run the chain on.
        output_schema: The Pydantic model class that defines the expected output shape.

    Returns:
        A Pydantic model instance with the extracted data.
    """
    chain = _build_gemini_chain(text, output_schema)
    return chain.invoke({"text": text})