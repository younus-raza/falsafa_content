# tests/utils/test_war_and_peace.py
from urllib.parse import urljoin
from falsafa_content.utils.war_and_peace import extract_links_in_page_order

# Fake BASE_URL matching your code
BASE_URL = "http://example.com/war-and-peace/"

def test_extract_links_returns_list(monkeypatch):
    html_snippet = """
    <html>
      <body>
        <a href="chapter1.html">Chapter 1</a>
        <a href="chapter2.htm">Chapter 2</a>
        <a href="skip.pdf">Skip Me</a>
      </body>
    </html>
    """

    # Patch BASE_URL inside the module
    monkeypatch.setattr(
        "falsafa_content.utils.war_and_peace.BASE_URL", BASE_URL
    )

    links = extract_links_in_page_order(html_snippet)

    assert isinstance(links, list)
    assert links == [
        urljoin(BASE_URL, "chapter1.html"),
        urljoin(BASE_URL, "chapter2.htm"),
    ]
