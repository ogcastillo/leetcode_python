from utils import get_logger

log = get_logger(__name__)

def contains_duplicate(nums: list[int]) -> bool:
    log.info(f"Init contains_duplicate func")
    log.info(f"raw list: {nums}")
    nums_sorted = sorted(nums)
    log.info(f"sorted list: {nums_sorted}")
    for i, value in enumerate(nums_sorted[:-1]):
            if value == nums_sorted[i + 1]:
                log.info(f"End contains_duplicate func")
                return True
    log.info(f"End contains_duplicate func")
    return False 