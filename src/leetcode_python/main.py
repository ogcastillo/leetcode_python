import sys
from utils import get_logger
from valid_anagram import valid_anagram

log = get_logger(__name__)

def main():
    log.info(f"Init main func")
    str1: str = "rat"
    str2: str  = "car"
    sol = valid_anagram(str1,str2)
    log.info(f"Solution: {sol}")
    log.info(f"End main func")

if __name__ == "__main__":
    log.info(f"Init script")
    main()
    log.info(f"End script")
    sys.exit()
