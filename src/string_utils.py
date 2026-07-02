"""String utility functions."""

import re
from typing import Dict, List, Optional


def reverse(s: str) -> str:
    """Reverse a string."""
    return s[::-1]


def is_palindrome(s: str) -> bool:
    """Check if a string is a palindrome (case-insensitive, ignoring non-alphanumeric)."""
    cleaned = re.sub(r"[^a-zA-Z0-9]", "", s).lower()
    return cleaned == cleaned[::-1]


def capitalize_words(s: str) -> str:
    """Capitalize the first letter of each word."""
    return " ".join(word.capitalize() for word in s.split())


def count_vowels(s: str) -> int:
    """Count the number of vowels in a string."""
    return sum(1 for c in s.lower() if c in "aeiou")


def count_consonants(s: str) -> int:
    """Count the number of consonants in a string."""
    return sum(1 for c in s.lower() if c.isalpha() and c not in "aeiou")


def word_frequency(text: str) -> Dict[str, int]:
    """Count the frequency of each word in a text."""
    words = text.lower().split()
    freq: Dict[str, int] = {}
    for word in words:
        cleaned = re.sub(r"[^\w]", "", word)
        if cleaned:
            freq[cleaned] = freq.get(cleaned, 0) + 1
    return freq


def truncate(s: str, max_length: int, suffix: str = "...") -> str:
    """Truncate a string to max_length, appending suffix if truncated."""
    if max_length < 0:
        raise ValueError("max_length must be non-negative")
    if len(s) <= max_length:
        return s
    if max_length <= len(suffix):
        return s[:max_length]
    return s[: max_length - len(suffix)] + suffix


def snake_to_camel(s: str) -> str:
    """Convert snake_case to camelCase."""
    components = s.split("_")
    return components[0] + "".join(x.capitalize() for x in components[1:])


def camel_to_snake(s: str) -> str:
    """Convert camelCase to snake_case."""
    result = re.sub(r"([A-Z]+)", r"_\1", s).lower()
    return result.lstrip("_")


def is_valid_email(email: str) -> bool:
    """Basic email validation.

    Rejects consecutive dots, leading/trailing dots in local or domain
    parts, and caps total length per RFC 5321.
    """
    if len(email) > 254:
        return False
    pattern = r"^[a-zA-Z0-9_%+-]+(?:\.[a-zA-Z0-9_%+-]+)*@[a-zA-Z0-9](?:[a-zA-Z0-9-]*[a-zA-Z0-9])?(?:\.[a-zA-Z0-9](?:[a-zA-Z0-9-]*[a-zA-Z0-9])?)*\.[a-zA-Z]{2,}$"
    return bool(re.match(pattern, email))


def extract_numbers(s: str) -> List[float]:
    """Extract all numbers (int and float) from a string."""
    pattern = r"-?\d+\.?\d*"
    return [float(x) for x in re.findall(pattern, s)]


def wrap_text(text: str, width: int) -> str:
    """Wrap text to a specified width."""
    if width <= 0:
        raise ValueError("width must be positive")
    words = text.split()
    lines: List[str] = []
    current_line: List[str] = []
    current_length = 0

    for word in words:
        if current_length + len(word) + len(current_line) > width:
            if current_line:
                lines.append(" ".join(current_line))
                current_line = [word]
                current_length = len(word)
            else:
                lines.append(word)
                current_length = 0
        else:
            current_line.append(word)
            current_length += len(word)

    if current_line:
        lines.append(" ".join(current_line))
    return "\n".join(lines)


def levenshtein_distance(s1: str, s2: str) -> int:
    """Compute the Levenshtein (edit) distance between two strings."""
    if len(s1) < len(s2):
        return levenshtein_distance(s2, s1)
    if len(s2) == 0:
        return len(s1)

    previous_row = list(range(len(s2) + 1))
    for i, c1 in enumerate(s1):
        current_row = [i + 1]
        for j, c2 in enumerate(s2):
            insertions = previous_row[j + 1] + 1
            deletions = current_row[j] + 1
            substitutions = previous_row[j] + (c1 != c2)
            current_row.append(min(insertions, deletions, substitutions))
        previous_row = current_row
    return previous_row[-1]


def find_longest_common_substring(s1: str, s2: str) -> str:
    """Find the longest common substring between two strings."""
    if not s1 or not s2:
        return ""
    m, n = len(s1), len(s2)
    result = ""
    length = 0
    dp = [[0] * (n + 1) for _ in range(m + 1)]

    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if s1[i - 1] == s2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
                if dp[i][j] > length:
                    length = dp[i][j]
                    result = s1[i - length : i]
    return result
