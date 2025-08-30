from typing import Any, Dict

from langchain_core.output_parsers import JsonOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI


EXTRACTOR_PROMPT: str = """
You are an expert document analyser specialising in audit reports. Your task is to extract specific information from the following audit document and provide confidence scores.

Document Text:
{document_text}

Please extract the following information and provide a confidence score (0.0 to 1.0) for each piece of information based on how certain you are about the extraction:

1. **Auditor's Name**: The name of the person or organization who conducted the audit
2. **Audit Date**: The date when the audit was performed (convert to YYYY-MM-DD format if possible)
3. **Factory/Supplier Name**: The name of the factory, supplier, or company being audited
4. **Non-compliance Findings**: A list of issues, violations, non-compliance items, or corrective actions mentioned in the document

For each extracted piece of information, assign a confidence score based on:
- 1.0: Explicitly stated with clear labels (e.g., "Auditor: John Smith")
- 0.8-0.9: Clear from context but not explicitly labeled
- 0.6-0.7: Inferred from surrounding text with reasonable certainty
- 0.4-0.5: Weak inference or ambiguous information
- 0.0-0.3: Very uncertain or no relevant information found

Return the results in this exact JSON format:
```json
{{
    "auditor_name": "extracted auditor name or null",
    "auditor_confidence": 0.0,
    "audit_date": "YYYY-MM-DD or extracted date format or null",
    "date_confidence": 0.0,
    "factory_name": "extracted factory/supplier name or null",
    "factory_confidence": 0.0,
    "findings": ["list", "of", "findings", "or", "empty", "list"],
    "findings_confidence": 0.0,
    "overall_confidence": 0.0
}}
```

Important notes:
- If you cannot find information, use null for strings and empty list for findings
- Be conservative with confidence scores - it's better to underestimate than overestimate
- For overall_confidence, use the average of all individual confidence scores
- Focus on the most relevant and clear information
"""


async def extract_with_llm(text: str) -> Dict[str, Any]:
    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash", convert_system_message_to_human=True
    )
    chat_prompt = ChatPromptTemplate.from_template(template=EXTRACTOR_PROMPT)

    chain = chat_prompt | llm | JsonOutputParser()

    result = await chain.ainvoke({"document_text": text})

    return result
