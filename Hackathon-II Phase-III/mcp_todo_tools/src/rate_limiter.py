import time
from collections import defaultdict
from typing import Dict
import threading
from datetime import datetime, timedelta
import hashlib

class TokenBucket:
    """
    Implements the token bucket algorithm for rate limiting
    """
    def __init__(self, capacity: int, refill_rate: float):
        """
        :param capacity: Maximum number of tokens in the bucket
        :param refill_rate: Number of tokens added per second
        """
        self.capacity = capacity
        self.refill_rate = refill_rate
        self.tokens = capacity  # Start with full bucket
        self.last_refill = time.time()
        self.lock = threading.Lock()

    def consume(self, tokens: int = 1) -> bool:
        """
        Attempt to consume tokens from the bucket
        :param tokens: Number of tokens to consume
        :return: True if successful, False if not enough tokens
        """
        with self.lock:
            # Refill the bucket based on elapsed time
            now = time.time()
            time_passed = now - self.last_refill
            new_tokens = time_passed * self.refill_rate

            self.tokens = min(self.capacity, self.tokens + new_tokens)
            self.last_refill = now

            # Check if we have enough tokens
            if self.tokens >= tokens:
                self.tokens -= tokens
                return True
            return False

    def get_available_tokens(self) -> float:
        """Get the current number of available tokens"""
        with self.lock:
            now = time.time()
            time_passed = now - self.last_refill
            new_tokens = time_passed * self.refill_rate
            return min(self.capacity, self.tokens + new_tokens)


class RateLimiter:
    """
    Rate limiter that manages token buckets for different keys (e.g., user IDs, IP addresses)
    """
    def __init__(self, default_capacity: int = 10, default_refill_rate: float = 1.0):
        """
        :param default_capacity: Default maximum number of tokens per key
        :param default_refill_rate: Default number of tokens added per second per key
        """
        self.default_capacity = default_capacity
        self.default_refill_rate = default_refill_rate
        self.buckets: Dict[str, TokenBucket] = defaultdict(lambda: TokenBucket(self.default_capacity, self.default_refill_rate))
        self.lock = threading.Lock()

    def is_allowed(self, key: str, tokens: int = 1) -> bool:
        """
        Check if the action is allowed based on rate limits
        :param key: Identifier for the client (user ID, IP, etc.)
        :param tokens: Number of tokens to consume
        :return: True if allowed, False if rate limit exceeded
        """
        # Create a new bucket if this is the first time seeing this key
        if key not in self.buckets:
            self.buckets[key] = TokenBucket(self.default_capacity, self.default_refill_rate)

        return self.buckets[key].consume(tokens)

    def get_remaining_tokens(self, key: str) -> float:
        """Get the number of remaining tokens for a key"""
        if key not in self.buckets:
            self.buckets[key] = TokenBucket(self.default_capacity, self.default_refill_rate)

        return self.buckets[key].get_available_tokens()

    def set_limits(self, key: str, capacity: int, refill_rate: float):
        """Set specific limits for a key"""
        self.buckets[key] = TokenBucket(capacity, refill_rate)

    def reset_bucket(self, key: str):
        """Reset the token bucket for a key"""
        if key in self.buckets:
            bucket = self.buckets[key]
            with bucket.lock:
                bucket.tokens = bucket.capacity
                bucket.last_refill = time.time()


class UserRateLimiter:
    """
    Specialized rate limiter for user-based rate limiting
    """
    def __init__(self):
        # Different rate limits for different types of operations
        self.global_limiter = RateLimiter(default_capacity=100, default_refill_rate=10.0)  # Overall requests
        self.per_user_limiter = RateLimiter(default_capacity=10, default_refill_rate=2.0)  # Per-user requests
        self.task_operations_limiter = RateLimiter(default_capacity=5, default_refill_rate=1.0)  # Task operations

    def is_request_allowed(self, user_id: str, request_type: str = "general") -> bool:
        """
        Check if a request is allowed based on multiple rate limiting factors
        """
        # Global rate limit (applies to all requests)
        if not self.global_limiter.is_allowed("global"):
            return False

        # Per-user rate limit
        if not self.per_user_limiter.is_allowed(f"user:{user_id}"):
            return False

        # Request-type specific rate limit
        if request_type == "task_operation":
            return self.task_operations_limiter.is_allowed(f"task_op:{user_id}")

        return True

    def get_reset_time(self, key: str) -> datetime:
        """
        Calculate when the rate limit will reset for a key
        """
        remaining = self.per_user_limiter.get_remaining_tokens(key)
        if remaining >= self.per_user_limiter.default_capacity:
            return datetime.now()
        # Calculate time to refill one token
        time_to_refill_one = 1.0 / self.per_user_limiter.default_refill_rate
        return datetime.now() + timedelta(seconds=time_to_refill_one)


# Global rate limiter instance
rate_limiter = UserRateLimiter()


def get_rate_limiter() -> UserRateLimiter:
    """Get the global rate limiter instance"""
    return rate_limiter


def check_rate_limit(user_id: str, request_type: str = "general") -> tuple[bool, dict]:
    """
    Check if a request is allowed and return rate limit information
    Returns (allowed: bool, rate_limit_info: dict)
    """
    allowed = rate_limiter.is_request_allowed(user_id, request_type)

    # Get rate limit information
    global_remaining = rate_limiter.global_limiter.get_remaining_tokens("global")
    user_remaining = rate_limiter.per_user_limiter.get_remaining_tokens(f"user:{user_id}")

    info = {
        "global_remaining": int(global_remaining),
        "user_remaining": int(user_remaining),
        "reset_time": rate_limiter.get_reset_time(f"user:{user_id}").isoformat()
    }

    if request_type == "task_operation":
        task_remaining = rate_limiter.task_operations_limiter.get_remaining_tokens(f"task_op:{user_id}")
        info["task_remaining"] = int(task_remaining)

    return allowed, info