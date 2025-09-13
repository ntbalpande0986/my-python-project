import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'src')))
from main import some_function
def test_sample():
    assert some_function() == "expected result"