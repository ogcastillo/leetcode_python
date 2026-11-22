import pytest
from leetcode_python.two_sum import two_sum

##arrange
cases = [
    ([2,7,11,15],9,[0,1]),  # Case 0
    ([],0,None)             # Case 1
]

@pytest.mark.smoke
@pytest.mark.regression
@pytest.mark.parametrize("nums,target,expected",[cases[0]])
def test_two_sum(nums,target,expected):
    ## act
    result = two_sum(nums,target)
    ## assert
    assert result == expected

@pytest.mark.regression
@pytest.mark.parametrize("nums,target,expected",[cases[1]])
def test_two_sum_empty(nums,target,expected):
    ## act
    result = two_sum(nums,target)
    ## assert
    assert result == expected