"""
Feature Engineering Module.
This module contains functions to transform raw data into features for the model.
"""

import hashlib


def hash_feature(value, n_buckets=1000):
    """
    Hashes a string value into a numerical bucket.

    Uses MD5 instead of Python's built-in hash(), which is randomized per
    process (PYTHONHASHSEED) and would map the same value to different
    buckets after every restart.

    Args:
        value (str): The input string to hash.
        n_buckets (int): The number of buckets (default 1000).

    Returns:
        int: The bucket index.
    """
    digest = hashlib.md5(str(value).encode("utf-8")).hexdigest()
    return int(digest, 16) % n_buckets
