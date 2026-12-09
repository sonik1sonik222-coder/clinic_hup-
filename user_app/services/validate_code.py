from django.core.cache import cache

CODE_TTL = 300


def save_code_to_cache(email: str, code: str, timeout: int = CODE_TTL) -> None:
    cache.set(f"verification-code:{email}", code, timeout=timeout)


def code_valid(email: str, code: str) -> bool:
    return cache.get(f"verification-code:{email}") == code


def delete_code_from_cache(email: str) -> None:
    cache.delete(f"verification-code:{email}")
