import pytest
from leetcode_python.contains_duplicate import contains_duplicate


##arrange
cases = [
    ([1,2,3,1],True), # Case 0
    ([1,2,3,4],False), # Case 1
    ([[1,1,1,3,3,4,3,2,4,2], True]) # Case 2
]

@pytest.mark.smoke
@pytest.mark.regression
@pytest.mark.parametrize("nums,expected",cases)
def test_contains_duplicate(nums,expected):
    ## act
        result = contains_duplicate(nums)
    ## assert
        assert result == expected