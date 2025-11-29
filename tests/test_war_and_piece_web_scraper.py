import pytest
from unittest.mock import patch, Mock
from falsafa_content.war_and_piece_web_scraper import WarAndPeaceScraper
from falsafa_content.utils.war_and_peace import BASE_URL

def test_run_calls_fetch_all_chapters():
    fake_html = f"""
        <a href='{BASE_URL}chapter1.html'>1</a>
        <a href='{BASE_URL}chapter2.html'>2</a>
    """

    # Patch the decorated _fetch method on the class
    with patch(
        "falsafa_content.war_and_piece_web_scraper.WarAndPeaceScraper._fetch",
        return_value=fake_html
    ):
        scraper = WarAndPeaceScraper(output_file="dummy.txt")

        # Patch _fetch_all_chapters to a Mock to avoid writing files
        scraper._fetch_all_chapters = Mock()
        scraper.run()

        expected_links = [
            f"{BASE_URL}chapter1.html",
            f"{BASE_URL}chapter2.html"
        ]

        assert scraper.links == expected_links
        scraper._fetch_all_chapters.assert_called_once()

def test_fetch_connection_error():
    scraper = WarAndPeaceScraper(output_file="dummy.txt")

    # Mock _fetch to raise a RetryableError
    scraper._fetch = Mock(side_effect=Exception("Connection error"))

    with pytest.raises(Exception, match="Connection error"):
        scraper.run()
