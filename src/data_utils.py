"""Data processing utility functions."""

from typing import Any, Callable, Dict, List, Optional, Tuple, TypeVar

T = TypeVar("T")


def flatten(nested_list: List, *, _depth: int = 0, max_depth: int = 100) -> List:
    """Flatten a nested list into a single list.

    Args:
        nested_list: The list to flatten.
        max_depth: Maximum nesting depth to recurse into (default 100).

    Raises:
        RecursionError: If nesting exceeds max_depth.
    """
    if _depth > max_depth:
        raise RecursionError(
            f"Maximum nesting depth ({max_depth}) exceeded; "
            "input may be circular or too deeply nested"
        )
    result = []
    for item in nested_list:
        if isinstance(item, list):
            result.extend(flatten(item, _depth=_depth + 1, max_depth=max_depth))
        else:
            result.append(item)
    return result


def chunk(lst: List[T], size: int) -> List[List[T]]:
    """Split a list into chunks of the given size."""
    if size <= 0:
        raise ValueError("Chunk size must be positive")
    return [lst[i : i + size] for i in range(0, len(lst), size)]


def unique(lst: List) -> List:
    """Return unique elements preserving order."""
    seen = set()
    result = []
    for item in lst:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result


def group_by(lst: List[T], key_func: Callable[[T], Any]) -> Dict[Any, List[T]]:
    """Group list elements by a key function."""
    groups: Dict[Any, List[T]] = {}
    for item in lst:
        key = key_func(item)
        if key not in groups:
            groups[key] = []
        groups[key].append(item)
    return groups


def deep_merge(dict1: Dict, dict2: Dict) -> Dict:
    """Deep merge two dictionaries. dict2 values override dict1."""
    result = dict1.copy()
    for key, value in dict2.items():
        if key in result and isinstance(result[key], dict) and isinstance(value, dict):
            result[key] = deep_merge(result[key], value)
        else:
            result[key] = value
    return result


def find(lst: List[T], predicate: Callable[[T], bool]) -> Optional[T]:
    """Find the first element matching a predicate."""
    for item in lst:
        if predicate(item):
            return item
    return None


def partition(lst: List[T], predicate: Callable[[T], bool]) -> Tuple[List[T], List[T]]:
    """Partition a list into two lists based on a predicate."""
    true_list: List[T] = []
    false_list: List[T] = []
    for item in lst:
        if predicate(item):
            true_list.append(item)
        else:
            false_list.append(item)
    return true_list, false_list


def sliding_window(lst: List[T], window_size: int) -> List[List[T]]:
    """Generate sliding windows over a list."""
    if window_size <= 0:
        raise ValueError("Window size must be positive")
    if window_size > len(lst):
        return [lst[:]] if lst else []
    return [lst[i : i + window_size] for i in range(len(lst) - window_size + 1)]


def frequency_count(lst: List) -> Dict[Any, int]:
    """Count the frequency of each element in a list."""
    freq: Dict[Any, int] = {}
    for item in lst:
        freq[item] = freq.get(item, 0) + 1
    return freq


def top_n(lst: List[T], n: int, key: Optional[Callable[[T], Any]] = None) -> List[T]:
    """Return the top n elements from a list."""
    if n <= 0:
        return []
    sorted_list = sorted(lst, key=key, reverse=True)
    return sorted_list[:n]


def zip_with_index(lst: List[T], start: int = 0) -> List[Tuple[int, T]]:
    """Zip list elements with their index."""
    return [(i + start, item) for i, item in enumerate(lst)]


def invert_dict(d: Dict) -> Dict:
    """Invert a dictionary (swap keys and values)."""
    return {v: k for k, v in d.items()}


def pluck(lst: List[Dict], key: str) -> List:
    """Extract a specific key from a list of dictionaries."""
    return [d.get(key) for d in lst]


def merge_sorted(list1: List, list2: List) -> List:
    """Merge two sorted lists into a single sorted list."""
    result = []
    i = j = 0
    while i < len(list1) and j < len(list2):
        if list1[i] <= list2[j]:
            result.append(list1[i])
            i += 1
        else:
            result.append(list2[j])
            j += 1
    result.extend(list1[i:])
    result.extend(list2[j:])
    return result
