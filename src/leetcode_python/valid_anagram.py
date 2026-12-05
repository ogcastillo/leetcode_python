from utils import get_logger

log=get_logger(__name__)

def valid_anagram(s: str, t: str) -> bool:
    log.info(f"init valid_anagram")
    if len(s) != len(t):
        return False
    log.info(f"str1: {s} and str2: {t} have the same length")
    str1 = sorted(s)
    str2 = sorted(t)
    log.info(f"sorted str1: {str1} and sorted str2: {str2}")
    for i, (char1,char2) in enumerate(zip(str1,str2)):
        log.info(f"i: {i} char_str1: {char1} char_str2: {char2}")
        if char1!=char2:
            log.info(f"end valid_anagram")
            return False
        log.info(f"end valid_anagram")
    log.info(f"end valid_anagram")
    return True