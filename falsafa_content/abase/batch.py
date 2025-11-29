from typing import (
    Awaitable,
    Callable,
    List,
    Optional,
    ParamSpec,
    TypeVar,
)
from functools import wraps
import os
import asyncio
from tqdm.asyncio import tqdm

P = ParamSpec("P")
T = TypeVar("T")   # Output type of fn
R = TypeVar("R")   # Output type of preprocessor

def batch_results_to_file(fn: Callable[P, Awaitable[T]],
                          urls: List[str],
                          file_path: str,
                          batch_size: int = 5,
                          preprocessor: Optional[Callable[[T], R]] = None,
                          overwrite_file: bool = True) -> Callable[P, Awaitable[None]] :
    """ 
    Batches async function calls and writes results to a file in order. Results are seperated by double newlines.
    :param fn: Async function to call for each URL.
    :param urls: List of URLs to process.
    :param file_path: Path to the output file.
    :param batch_size: Number of concurrent calls to make. default is 5.
    :param preprocessor: Optional function to preprocess each result before writing to file.
    :param overwrite_file: Whether to overwrite the file if it exists.
    :return: Wrapper function that processes the URLs in batches and writes to file.
    """
    assert len(urls) > 0, "URLs list is empty."
    if os.path.exists(file_path):
        if overwrite_file:
            os.remove(file_path)
            print(f"✅ Deleted file: {file_path}")
        else:
            raise FileExistsError(f"File {file_path} already exists.")  
        
    @wraps(fn)
    async def wrapper(*args, **kwargs):
        # Wrap the range with tqdm to show progress
        for i in tqdm(range(0, len(urls), batch_size), desc="Processing batches"):
            batch = urls[i:i + batch_size]
            tasks = [fn(item, *args, **kwargs) for item in batch]
            batch_results = await asyncio.gather(*tasks)

            # Write results to file
            with open(file_path, "a", encoding="utf-8") as f:
                for result in batch_results:
                    if result is not None:
                        f.write(preprocessor(result) if preprocessor else result)
                        f.write("\n\n")  # Separate each item by double newlines
    return wrapper