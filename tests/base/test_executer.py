import pytest
from unittest.mock import patch, mock_open, call
from falsafa_content.base.executer import results_to_file

def test_results_to_file_writes_correctly():
    urls = ["url1", "url2", "url3"]

    def fetch_data(url):
        return f"data for {url}"

    def upper_case(s):
        return s.upper()

    with patch("falsafa_content.base.executer.tqdm", lambda x, **kwargs: x), \
         patch("falsafa_content.base.executer.os.path.exists", return_value=False), \
         patch("falsafa_content.base.executer.open", new_callable=mock_open) as m_open:

        wrapper = results_to_file(fetch_data, urls, "dummy.txt", preprocessor=upper_case)
        wrapper()

    handle = m_open()
    expected_writes = [
        call("DATA FOR URL1"), call("\n\n"),
        call("DATA FOR URL2"), call("\n\n"),
        call("DATA FOR URL3"), call("\n\n"),
    ]

    handle.write.assert_has_calls(expected_writes, any_order=False)
