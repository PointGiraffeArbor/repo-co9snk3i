"""Comprehensive tests for data_utils module."""

import pytest

from src.data_utils import (
    chunk,
    deep_merge,
    find,
    flatten,
    frequency_count,
    group_by,
    invert_dict,
    merge_sorted,
    partition,
    pluck,
    sliding_window,
    top_n,
    unique,
    zip_with_index,
)


class TestFlatten:
    def test_flat_list(self):
        assert flatten([1, 2, 3]) == [1, 2, 3]

    def test_nested_list(self):
        assert flatten([1, [2, 3], [4, [5, 6]]]) == [1, 2, 3, 4, 5, 6]

    def test_deeply_nested(self):
        assert flatten([[[1]], [[2]], [[3]]]) == [1, 2, 3]

    def test_empty_list(self):
        assert flatten([]) == []

    def test_mixed_types(self):
        assert flatten([1, ["a", "b"], [True, [None]]]) == [1, "a", "b", True, None]


class TestChunk:
    def test_even_chunks(self):
        assert chunk([1, 2, 3, 4], 2) == [[1, 2], [3, 4]]

    def test_uneven_chunks(self):
        assert chunk([1, 2, 3, 4, 5], 2) == [[1, 2], [3, 4], [5]]

    def test_chunk_size_larger_than_list(self):
        assert chunk([1, 2], 5) == [[1, 2]]

    def test_empty_list(self):
        assert chunk([], 3) == []

    def test_invalid_size(self):
        with pytest.raises(ValueError, match="Chunk size must be positive"):
            chunk([1, 2, 3], 0)
        with pytest.raises(ValueError):
            chunk([1, 2, 3], -1)


class TestUnique:
    def test_with_duplicates(self):
        assert unique([1, 2, 2, 3, 1, 4]) == [1, 2, 3, 4]

    def test_no_duplicates(self):
        assert unique([1, 2, 3]) == [1, 2, 3]

    def test_empty_list(self):
        assert unique([]) == []

    def test_preserves_order(self):
        assert unique([3, 1, 2, 1, 3]) == [3, 1, 2]


class TestGroupBy:
    def test_group_by_length(self):
        result = group_by(["hi", "hey", "hello", "ha"], len)
        assert result == {2: ["hi", "ha"], 3: ["hey"], 5: ["hello"]}

    def test_group_by_parity(self):
        result = group_by([1, 2, 3, 4, 5], lambda x: x % 2)
        assert result == {1: [1, 3, 5], 0: [2, 4]}

    def test_empty_list(self):
        assert group_by([], lambda x: x) == {}


class TestDeepMerge:
    def test_simple_merge(self):
        assert deep_merge({"a": 1}, {"b": 2}) == {"a": 1, "b": 2}

    def test_override_value(self):
        assert deep_merge({"a": 1}, {"a": 2}) == {"a": 2}

    def test_nested_merge(self):
        d1 = {"a": {"b": 1, "c": 2}}
        d2 = {"a": {"c": 3, "d": 4}}
        assert deep_merge(d1, d2) == {"a": {"b": 1, "c": 3, "d": 4}}

    def test_nested_override_with_non_dict(self):
        d1 = {"a": {"b": 1}}
        d2 = {"a": "string"}
        assert deep_merge(d1, d2) == {"a": "string"}

    def test_empty_dicts(self):
        assert deep_merge({}, {}) == {}
        assert deep_merge({"a": 1}, {}) == {"a": 1}


class TestFind:
    def test_found(self):
        assert find([1, 2, 3, 4], lambda x: x > 2) == 3

    def test_not_found(self):
        assert find([1, 2, 3], lambda x: x > 5) is None

    def test_empty_list(self):
        assert find([], lambda x: True) is None


class TestPartition:
    def test_basic_partition(self):
        evens, odds = partition([1, 2, 3, 4, 5], lambda x: x % 2 == 0)
        assert evens == [2, 4]
        assert odds == [1, 3, 5]

    def test_all_true(self):
        true_list, false_list = partition([2, 4, 6], lambda x: x % 2 == 0)
        assert true_list == [2, 4, 6]
        assert false_list == []

    def test_empty_list(self):
        true_list, false_list = partition([], lambda x: True)
        assert true_list == []
        assert false_list == []


class TestSlidingWindow:
    def test_basic_window(self):
        assert sliding_window([1, 2, 3, 4, 5], 3) == [[1, 2, 3], [2, 3, 4], [3, 4, 5]]

    def test_window_equals_list(self):
        assert sliding_window([1, 2, 3], 3) == [[1, 2, 3]]

    def test_window_larger_than_list(self):
        assert sliding_window([1, 2], 5) == [[1, 2]]

    def test_empty_list(self):
        assert sliding_window([], 3) == []

    def test_invalid_window_size(self):
        with pytest.raises(ValueError, match="Window size must be positive"):
            sliding_window([1, 2, 3], 0)


class TestFrequencyCount:
    def test_basic(self):
        assert frequency_count([1, 2, 2, 3, 3, 3]) == {1: 1, 2: 2, 3: 3}

    def test_empty(self):
        assert frequency_count([]) == {}

    def test_strings(self):
        assert frequency_count(["a", "b", "a"]) == {"a": 2, "b": 1}


class TestTopN:
    def test_basic(self):
        assert top_n([1, 5, 3, 2, 4], 3) == [5, 4, 3]

    def test_with_key(self):
        data = [{"name": "a", "score": 3}, {"name": "b", "score": 1}, {"name": "c", "score": 5}]
        result = top_n(data, 2, key=lambda x: x["score"])
        assert result == [{"name": "c", "score": 5}, {"name": "a", "score": 3}]

    def test_n_zero(self):
        assert top_n([1, 2, 3], 0) == []

    def test_n_greater_than_list(self):
        assert top_n([1, 2], 5) == [2, 1]


class TestZipWithIndex:
    def test_default_start(self):
        assert zip_with_index(["a", "b", "c"]) == [(0, "a"), (1, "b"), (2, "c")]

    def test_custom_start(self):
        assert zip_with_index(["a", "b"], start=5) == [(5, "a"), (6, "b")]

    def test_empty(self):
        assert zip_with_index([]) == []


class TestInvertDict:
    def test_basic(self):
        assert invert_dict({"a": 1, "b": 2}) == {1: "a", 2: "b"}

    def test_empty(self):
        assert invert_dict({}) == {}

    def test_duplicate_values_raises(self):
        with pytest.raises(ValueError, match="duplicate value"):
            invert_dict({"a": 1, "b": 1})


class TestPluck:
    def test_basic(self):
        data = [{"name": "Alice", "age": 30}, {"name": "Bob", "age": 25}]
        assert pluck(data, "name") == ["Alice", "Bob"]

    def test_missing_key(self):
        data = [{"name": "Alice"}, {"name": "Bob", "age": 25}]
        assert pluck(data, "age") == [None, 25]

    def test_empty_list(self):
        assert pluck([], "key") == []

    def test_non_dict_item_raises(self):
        with pytest.raises(TypeError, match="Expected dict at index 1"):
            pluck([{"a": 1}, "not_a_dict"], "a")


class TestMergeSorted:
    def test_basic(self):
        assert merge_sorted([1, 3, 5], [2, 4, 6]) == [1, 2, 3, 4, 5, 6]

    def test_one_empty(self):
        assert merge_sorted([], [1, 2, 3]) == [1, 2, 3]
        assert merge_sorted([1, 2, 3], []) == [1, 2, 3]

    def test_both_empty(self):
        assert merge_sorted([], []) == []

    def test_duplicates(self):
        assert merge_sorted([1, 2, 2], [2, 3, 3]) == [1, 2, 2, 2, 3, 3]

    def test_unsorted_list1_raises(self):
        with pytest.raises(ValueError, match="list1 is not sorted"):
            merge_sorted([3, 1, 2], [1, 2, 3])

    def test_unsorted_list2_raises(self):
        with pytest.raises(ValueError, match="list2 is not sorted"):
            merge_sorted([1, 2, 3], [3, 1, 2])
