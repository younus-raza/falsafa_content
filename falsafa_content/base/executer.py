from functools import wraps
import os
from tqdm.asyncio import tqdm


def results_to_file(fn, urls, file_path, preprocessor=None, overwrite_file=True):
    """
    Function calls and writes results to a file in order. Results are seperated by double newlines.
    :param fn: function to call for each URL.
    :param urls: List of URLs to process.
    :param file_path: Path to the output file.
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
    def wrapper(*args, **kwargs):
        with open(file_path, "a", encoding="utf-8") as f:
            for i in tqdm(range(0, len(urls), 1), desc="Processing"):
                result = fn(urls[i], *args, **kwargs)
                if result is not None:
                    f.write(preprocessor(result) if preprocessor else result)
                    f.write("\n\n")  # Separate each item in the batch by double newlines
                    
    return wrapper