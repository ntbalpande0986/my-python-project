import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'src')))
def test_sample():
    assert 2 + 2 == 4
from main import some_function

