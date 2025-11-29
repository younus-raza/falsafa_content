from typing import Callable, List, Optional
import requests
from .base.retry import retry
from .base.exceptions import RetryableError
from .base.executer import results_to_file
from .utils.war_and_peace import extract_links_in_page_order, BASE_URL, extract_text

RETRYABLE_STATUS_CODES:list[int] = [500, 502, 503, 504]

class WarAndPeaceScraper:
    def __init__(self, output_file:str, timeout=30):
        self.base_url = BASE_URL
        self.timeout = timeout
        self.links = []
        self.output_file = output_file


    def run(self):
        self.links = extract_links_in_page_order(self._fetch(self.base_url))
        self._fetch_all_chapters()

    @retry
    def _fetch(self, url:str) -> str:
        try:
            response = requests.get(url, timeout=self.timeout)
            if response.status_code in RETRYABLE_STATUS_CODES:
                raise RetryableError(f"Retryable status code: {response.status_code}")
            response.raise_for_status()
            return response.text
        except (requests.ConnectionError, requests.Timeout) as e:
            raise RetryableError(str(e)) from e
    
    def _fetch_all_chapters(self):
        fn: Callable[[], None] = results_to_file(self._fetch, self.links,
                            file_path=self.output_file,
                            preprocessor=extract_text)
        fn()


def main():
    scraper = WarAndPeaceScraper(output_file="data/books/war-and-peace.txt",
                                  timeout=30)
    scraper.run()
    print(f"Saved war-and-peace.txt with {len(scraper.links)} chapters in exact page order!")

if __name__ == "__main__":
    main()