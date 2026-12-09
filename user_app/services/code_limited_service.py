from django.core.cache import cache

LIMIT_TTL = 60


def is_code_limited(email: str) -> bool:
    return cache.get(f"verification-limit:{email}") is not None


def set_code_limited(email: str) -> None:
    cache.set(f"verification-limit:{email}", True, timeout=LIMIT_TTL)
