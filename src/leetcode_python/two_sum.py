import sys
from utils import get_logger

log = get_logger(__name__)

def two_sum(nums, target):
    log.info(f"Finding two sum for nums: {nums} and target: {target}")
    if nums is None:
        return None
    for i in range(len(nums)):
            for j in range(i+1, len(nums)):
                if nums[i] + nums[j] == target:
                    return [i, j]

    

def main():
    nums = [2, 7, 11, 15]
    target = 9
    two_sum_result = two_sum(nums, target)
    log.info(f"Two sum result: {two_sum_result}")
    return None


if __name__ == "__main__":
    log.info("Starting two sum solution...")
    sys.exit(main())
