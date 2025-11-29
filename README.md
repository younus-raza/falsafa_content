# Falsafa Content
**Falsafa Content** is a Python package for scraping **War and Peace** (or other texts) from the web, providing both **synchronous** and **asynchronous** scrapers. It also includes utilities to extract chapter links and content in proper order.

---
## Features
- Async web scraping with `aiohttp` for high performance.
- Sync web scraping using `requests`.
- Automatic retries on temporary errors.
- Save chapters to files with proper ordering.
- Utilities to parse HTML and extract text.

---
## InstallationYou can install directly from Git:
```
pip install git+https://github.com/younus-raza/falsafa_content.git
```

## Usage
### Async
```
import asyncio
from falsafa_content import WarAndPeaceScraper

async def main():
    async with WarAndPeaceScraper(output_file="data/books/war-and-peace.txt") as scraper:
        await scraper.run()
        print(f"Saved {len(scraper.links)} chapters.")

asyncio.run(main())
```
### Sync
```
from falsafa_content import WarAndPeaceScraper

scraper = WarAndPeaceScraper(output_file="data/books/war-and-peace.txt")
scraper.run()
print(f"Saved {len(scraper.links)} chapters.")
```