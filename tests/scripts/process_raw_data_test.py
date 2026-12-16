import pytest

from scripts.process_raw_data import process_line

def test_process_line():
    assert process_line("Hello.\tWorld!\tSource") == "hello,world"

