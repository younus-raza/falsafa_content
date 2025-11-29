import asyncio
from typing import List, Callable, Awaitable
from aiohttp import ClientConnectionError, ClientSession, TCPConnector, ClientTimeout

from .base.exceptions import RetryableError
from .abase.retry import retry
from .abase.batch import batch_results_to_file
from .utils.war_and_peace import extract_links_in_page_order, BASE_URL, extract_text

RETRYABLE_STATUS_CODES: List[int] = [500, 502, 503, 504]

class WarAndPeaceScraper:
    def __init__(self, output_file:str, max_concurrent_batch_size: int = 5, timeout: int = 30):
        self.base_url: str = BASE_URL
        self.max_concurrent_batch_size: int = max_concurrent_batch_size
        self.session: ClientSession | None = None
        self.timeout: int = timeout
        self.links: List[str] = []
        self.output_file: str = output_file
    
    async def __aenter__(self) -> "WarAndPeaceScraper":
        connector = TCPConnector(limit_per_host=self.max_concurrent_batch_size)
        self.session = ClientSession(connector=connector,
                                     timeout=ClientTimeout(total=self.timeout))
        return self
    
    async def __aexit__(self, exc_type, exc, tb):
        await self.session.close()

    async def run(self):
        self.links = extract_links_in_page_order(await self._fetch(self.base_url))
        await self._fetch_all_chapters()

    @retry
    async def _fetch(self, url: str) -> str:
        async with self.session.get(url) as response:
            try:
                response.raise_for_status()
                if response.status in RETRYABLE_STATUS_CODES:
                    raise RetryableError(f"Retryable status code: {response.status}")
                return await response.text()
            except (ClientConnectionError, asyncio.TimeoutError, TimeoutError) as e:
                raise RetryableError(str(e)) from e
            
    
    async def _fetch_all_chapters(self):
        fn:  Callable[[], Awaitable[None]] = batch_results_to_file(self._fetch, self.links,
                                   batch_size=self.max_concurrent_batch_size,
                                   file_path=self.output_file,
                                   preprocessor=extract_text)
        await fn()


async def main():
    async with WarAndPeaceScraper(output_file="data/books/war-and-peace.txt",
                                  max_concurrent_batch_size=5,
                                  timeout=30) as scraper:
        await scraper.run()
        print(f"Saved war-and-peace.txt with {len(scraper.links)} chapters in exact page order!")

if __name__ == "__main__":
    asyncio.run(main())