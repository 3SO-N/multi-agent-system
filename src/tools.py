# Web search and report saving tools
import os
from pathlib import Path
from datetime import datetime


def web_search(query: str, max_results: int = 5) -> list:
    """Search the web using DuckDuckGo and return results"""
    from ddgs import DDGS
    with DDGS() as ddgs:
        results = list(ddgs.text(query, max_results=max_results))
    return results  # list of dicts: {title, href, body}


def format_results(results: list) -> str:
    """Format search results as human-readable text"""
    if not results:
        return "No search results available."

    formatted_parts = []
    for i, result in enumerate(results, 1):
        title = result.get("title", "No title")
        href = result.get("href", "")
        body = result.get("body", "No description")
        part = f"Result {i}:\nTitle: {title}\nURL: {href}\nSummary: {body}"
        formatted_parts.append(part)

    return "\n\n---\n\n".join(formatted_parts)


def save_report(content: str, filename: str) -> str:
    """Save report to outputs/reports and return the full path"""
    reports_dir = Path(__file__).parent.parent / "outputs" / "reports"
    reports_dir.mkdir(parents=True, exist_ok=True)

    # Add timestamp if filename has no extension
    if not Path(filename).suffix:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{filename}_{timestamp}.md"

    file_path = reports_dir / filename

    with open(file_path, "w", encoding="utf-8") as f:
        f.write(content)

    return str(file_path)
