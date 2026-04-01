from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from PyPDF2 import PdfReader


EXTRACTION_PROMPT = (
    "You are a government contract analyst. Extract ALL compliance clauses from this contract "
    "document. For each clause found, extract: (1) the clause number (e.g. FAR 52.204-21), "
    "(2) clause title, (3) the full obligation text as written in the contract, (4) any due "
    "dates or renewal periods mentioned, (5) whether it has a subcontractor flowdown "
    "requirement. Format as JSON array with fields: clauseNumber, clauseTitle, obligationText, "
    "dueDate, hasFlowdown."
)


def extract_pdf_text(pdf_path: str | Path) -> str:
    reader = PdfReader(str(pdf_path))
    return "\n".join(page.extract_text() or "" for page in reader.pages)


def build_llm_prompt(contract_text: str) -> str:
    return f"{EXTRACTION_PROMPT}\n\nCONTRACT TEXT:\n{contract_text}"


def run_palantir_model(prompt: str, model: str = "gpt-4") -> list[dict[str, Any]]:
    try:
        from palantir_models import language_model  # type: ignore
    except ImportError as error:  # pragma: no cover
        raise RuntimeError(
            "palantir_models is not installed in this environment. Use this module inside Foundry "
            "or add a compatible local shim for testing."
        ) from error

    response = language_model(model=model).complete(prompt)
    try:
        return json.loads(response)
    except json.JSONDecodeError as error:
        raise ValueError("Model output was not valid JSON") from error


def extract_clauses_from_pdf(pdf_path: str | Path, model: str = "gpt-4") -> list[dict[str, Any]]:
    contract_text = extract_pdf_text(pdf_path)
    prompt = build_llm_prompt(contract_text)
    return run_palantir_model(prompt, model=model)

