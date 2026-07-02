"""Input validation utility functions."""

import re
from datetime import datetime
from typing import Any, Dict, List, Optional, Tuple


def validate_range(value: float, min_val: float, max_val: float) -> bool:
    """Check if a value is within a range (inclusive)."""
    return min_val <= value <= max_val


def validate_length(s: str, min_len: int = 0, max_len: Optional[int] = None) -> bool:
    """Validate string length is within bounds."""
    if len(s) < min_len:
        return False
    if max_len is not None and len(s) > max_len:
        return False
    return True


def validate_password(password: str) -> Tuple[bool, List[str]]:
    """Validate password strength. Returns (is_valid, list_of_issues)."""
    issues = []
    if len(password) < 8:
        issues.append("Password must be at least 8 characters long")
    if not re.search(r"[A-Z]", password):
        issues.append("Password must contain at least one uppercase letter")
    if not re.search(r"[a-z]", password):
        issues.append("Password must contain at least one lowercase letter")
    if not re.search(r"\d", password):
        issues.append("Password must contain at least one digit")
    if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        issues.append("Password must contain at least one special character")
    return (len(issues) == 0, issues)


def validate_url(url: str) -> bool:
    """Basic URL validation.

    Rejects leading/trailing hyphens or dots in domain labels and
    caps total length at 2083 characters (browser practical limit).
    """
    if len(url) > 2083:
        return False
    pattern = r"^https?://[a-zA-Z0-9](?:[a-zA-Z0-9-]*[a-zA-Z0-9])?(?:\.[a-zA-Z0-9](?:[a-zA-Z0-9-]*[a-zA-Z0-9])?)*\.[a-zA-Z]{2,}(?::\d{1,5})?(/\S*)?$"
    return bool(re.match(pattern, url))


def validate_ip_address(ip: str) -> bool:
    """Validate an IPv4 address."""
    parts = ip.split(".")
    if len(parts) != 4:
        return False
    for part in parts:
        try:
            num = int(part)
            if num < 0 or num > 255:
                return False
            if part != str(num):
                return False
        except ValueError:
            return False
    return True


def validate_date(date_str: str, fmt: str = "%Y-%m-%d") -> bool:
    """Validate a date string against a format."""
    try:
        datetime.strptime(date_str, fmt)
        return True
    except ValueError:
        return False


def validate_credit_card(number: str) -> bool:
    """Validate a credit card number using the Luhn algorithm."""
    digits = number.replace(" ", "").replace("-", "")
    if not digits.isdigit():
        return False
    if len(digits) < 13 or len(digits) > 19:
        return False
    total = 0
    reverse_digits = digits[::-1]
    for i, d in enumerate(reverse_digits):
        n = int(d)
        if i % 2 == 1:
            n *= 2
            if n > 9:
                n -= 9
        total += n
    return total % 10 == 0


def validate_phone(phone: str) -> bool:
    """Validate a US phone number format."""
    cleaned = re.sub(r"[\s\-\(\)\.]", "", phone)
    if cleaned.startswith("+1"):
        cleaned = cleaned[2:]
    elif cleaned.startswith("1") and len(cleaned) == 11:
        cleaned = cleaned[1:]
    return bool(re.match(r"^\d{10}$", cleaned))


def validate_json_schema(data: Any, schema: Dict) -> Tuple[bool, List[str]]:
    """Simple JSON schema validation (type checking only)."""
    errors = []
    _validate_schema_recursive(data, schema, "", errors)
    return (len(errors) == 0, errors)


def _validate_schema_recursive(data: Any, schema: Dict, path: str, errors: List[str]):
    """Recursively validate data against a schema."""
    expected_type = schema.get("type")

    type_map = {
        "string": str,
        "integer": int,
        "number": (int, float),
        "boolean": bool,
        "list": list,
        "dict": dict,
        "null": type(None),
    }

    if expected_type and expected_type in type_map:
        expected = type_map[expected_type]
        if not isinstance(data, expected):
            errors.append(f"{path or 'root'}: expected {expected_type}, got {type(data).__name__}")
            return

    if expected_type == "dict" and "properties" in schema:
        if isinstance(data, dict):
            for key, sub_schema in schema["properties"].items():
                if key in data:
                    _validate_schema_recursive(
                        data[key], sub_schema, f"{path}.{key}" if path else key, errors
                    )
                elif schema.get("required") and key in schema["required"]:
                    errors.append(f"{path}.{key} if path else key: required field missing")

    if expected_type == "list" and "items" in schema:
        if isinstance(data, list):
            for i, item in enumerate(data):
                _validate_schema_recursive(
                    item, schema["items"], f"{path}[{i}]", errors
                )
