# utils.py
import re
import time
import logging
from typing import Callable
from functools import wraps

def normalize_company_name(name: str) -> str:
    """
    Normalize company names for deduplication:
    - lowercase
    - remove punctuation
    - collapse whitespace
    """
    if not name:
        return ""
    s = name.lower()
    s = re.sub(r"[^\w\s]", " ", s)   # remove punctuation (keep underscore/word chars)
    s = re.sub(r"\s+", " ", s).strip()
    return s

def retry(exceptions, tries=3, delay_seconds=1, backoff=2, logger=None):
    """
    Simple retry decorator.
    """
    def deco_retry(f: Callable):
        @wraps(f)
        def f_retry(*args, **kwargs):
            mtries, mdelay = tries, delay_seconds
            while mtries > 1:
                try:
                    return f(*args, **kwargs)
                except exceptions as e:
                    msg = f"{f.__name__} failed with {e}, retrying in {mdelay} sec..."
                    if logger:
                        logger.warning(msg)
                    else:
                        print(msg)
                    time.sleep(mdelay)
                    mtries -= 1
                    mdelay *= backoff
            # final try
            return f(*args, **kwargs)
        return f_retry
    return deco_retry
