from urllib.parse import urljoin
from bs4 import BeautifulSoup
from typing import List


BASE_URL = "https://www.marxists.org/archive/tolstoy/1869/war-and-peace/"

def extract_links_in_page_order(index_html: str) -> List[str]:
    """
    Extract chapter links in EXACT document order.

    Expected HTML structure
    -----------------------
    The function expects an index page containing <a> tags whose `href`
    attributes point to chapter files inside the War & Peace directory:

        <html>
        <body>
            <a href="/war-and-peace/chapter1.html">Chapter 1</a>
            <a href="/war-and-peace/chapter2.html">Chapter 2</a>
            ...
        </body>
        </html>

    The function:
      - reads every <a href="...">
      - keeps only .htm/.html files
      - keeps only links under /war-and-peace/
      - preserves the exact order they appear in the document
      - removes duplicates
    """
    soup = BeautifulSoup(index_html, "html.parser")
    seen = set()
    ordered_links = []

    # Iterate in EXACT document order
    for a in soup.find_all("a", href=True):
        href = a["href"]

        # Only keep .htm/html files inside the directory
        if not href.endswith((".htm", ".html")):
            continue

        full = urljoin(BASE_URL, href)

        # Avoid leaving the War & Peace directory
        if "/war-and-peace/" not in full:
            continue

        # Avoid duplicates while preserving order
        if full not in seen:
            seen.add(full)
            ordered_links.append(full)

    return ordered_links

def extract_text(html: str) -> str:
    """
    Extract and return the main text content from a War & Peace chapter HTML page.
    """
    soup = BeautifulSoup(html, "html.parser")

    paragraphs = soup.find_all("p")
    lines = []
    for p in paragraphs:
        t = p.get_text(strip=True)
        if t:
            lines.append(t)

    return "\n".join(lines)