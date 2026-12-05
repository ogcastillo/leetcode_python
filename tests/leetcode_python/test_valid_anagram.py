import pytest
from leetcode_python.valid_anagram import valid_anagram


#arrange
cases = [
    ("anagram","nagaram",True), # Case 0
    ("rat","car", False) # Case 1
]

@pytest.mark.smoke
@pytest.mark.regression
@pytest.mark.parametrize("s,t,expected",cases)
def test_valid_anagram(s,t,expected):
    # act
    result = valid_anagram(s,t)

    # assert
    assert result == expected