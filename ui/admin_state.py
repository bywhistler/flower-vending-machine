import time
from config import MAX_FAIL, LOCKOUT_TIME

fail_count = 0
lock_until = 0

def can_access():
    return time.time() > lock_until

def record_fail():
    global fail_count, lock_until
    fail_count += 1
    if fail_count >= MAX_FAIL:
        lock_until = time.time() + LOCKOUT_TIME
        fail_count = 0

def reset_fail():
    global fail_count
    fail_count = 0
