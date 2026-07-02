"""Comprehensive tests for string_utils module."""

import pytest

from src.string_utils import (
    camel_to_snake,
    capitalize_words,
    count_consonants,
    count_vowels,
    extract_numbers,
    find_longest_common_substring,
    is_palindrome,
    is_valid_email,
    levenshtein_distance,
    reverse,
    snake_to_camel,
    truncate,
    word_frequency,
    wrap_text,
)


class TestReverse:
    def test_basic(self):
        assert reverse("hello") == "olleh"

    def test_empty(self):
        assert reverse("") == ""

    def test_single_char(self):
        assert reverse("a") == "a"

    def test_palindrome(self):
        assert reverse("racecar") == "racecar"


class TestIsPalindrome:
    def test_simple_palindrome(self):
        assert is_palindrome("racecar") is True

    def test_case_insensitive(self):
        assert is_palindrome("RaceCar") is True

    def test_with_spaces_and_punctuation(self):
        assert is_palindrome("A man, a plan, a canal: Panama") is True

    def test_not_palindrome(self):
        assert is_palindrome("hello") is False

    def test_empty_string(self):
        assert is_palindrome("") is True

    def test_single_char(self):
        assert is_palindrome("a") is True


class TestCapitalizeWords:
    def test_basic(self):
        assert capitalize_words("hello world") == "Hello World"

    def test_already_capitalized(self):
        assert capitalize_words("Hello World") == "Hello World"

    def test_single_word(self):
        assert capitalize_words("hello") == "Hello"

    def test_empty_string(self):
        assert capitalize_words("") == ""


class TestCountVowels:
    def test_basic(self):
        assert count_vowels("hello") == 2

    def test_no_vowels(self):
        assert count_vowels("rhythm") == 0

    def test_all_vowels(self):
        assert count_vowels("aeiou") == 5

    def test_case_insensitive(self):
        assert count_vowels("AEIOU") == 5

    def test_empty(self):
        assert count_vowels("") == 0


class TestCountConsonants:
    def test_basic(self):
        assert count_consonants("hello") == 3

    def test_no_consonants(self):
        assert count_consonants("aeiou") == 0

    def test_with_numbers(self):
        assert count_consonants("h3llo") == 3

    def test_empty(self):
        assert count_consonants("") == 0


class TestWordFrequency:
    def test_basic(self):
        result = word_frequency("the cat sat on the mat")
        assert result["the"] == 2
        assert result["cat"] == 1

    def test_case_insensitive(self):
        result = word_frequency("Hello hello HELLO")
        assert result["hello"] == 3

    def test_with_punctuation(self):
        result = word_frequency("hello, world! hello.")
        assert result["hello"] == 2
        assert result["world"] == 1

    def test_empty(self):
        assert word_frequency("") == {}


class TestTruncate:
    def test_no_truncation_needed(self):
        assert truncate("hi", 10) == "hi"

    def test_truncation(self):
        assert truncate("hello world", 8) == "hello..."

    def test_max_length_less_than_suffix(self):
        assert truncate("hello world", 2) == "he"

    def test_invalid_max_length(self):
        with pytest.raises(ValueError, match="max_length must be non-negative"):
            truncate("hello", -1)

    def test_custom_suffix(self):
        assert truncate("hello world", 8, suffix="--") == "hello --"


class TestSnakeToCamel:
    def test_basic(self):
        assert snake_to_camel("hello_world") == "helloWorld"

    def test_multiple_words(self):
        assert snake_to_camel("my_variable_name") == "myVariableName"

    def test_single_word(self):
        assert snake_to_camel("hello") == "hello"


class TestCamelToSnake:
    def test_basic(self):
        assert camel_to_snake("helloWorld") == "hello_world"

    def test_multiple_words(self):
        assert camel_to_snake("myVariableName") == "my_variable_name"

    def test_single_word(self):
        assert camel_to_snake("hello") == "hello"

    def test_starts_with_upper(self):
        assert camel_to_snake("HelloWorld") == "hello_world"


class TestIsValidEmail:
    def test_valid_email(self):
        assert is_valid_email("user@example.com") is True

    def test_valid_with_dots(self):
        assert is_valid_email("first.last@example.com") is True

    def test_valid_with_plus(self):
        assert is_valid_email("user+tag@example.com") is True

    def test_invalid_no_at(self):
        assert is_valid_email("userexample.com") is False

    def test_invalid_no_domain(self):
        assert is_valid_email("user@") is False

    def test_empty(self):
        assert is_valid_email("") is False


class TestExtractNumbers:
    def test_integers(self):
        assert extract_numbers("I have 3 cats and 2 dogs") == [3.0, 2.0]

    def test_floats(self):
        assert extract_numbers("Price is 3.99 and tax is 0.50") == [3.99, 0.50]

    def test_negative_numbers(self):
        assert extract_numbers("Temperature is -5 degrees") == [-5.0]

    def test_no_numbers(self):
        assert extract_numbers("no numbers here") == []

    def test_empty(self):
        assert extract_numbers("") == []


class TestWrapText:
    def test_basic_wrap(self):
        result = wrap_text("hello world foo bar", 11)
        assert "hello world" in result or "hello" in result

    def test_no_wrap_needed(self):
        assert wrap_text("short", 20) == "short"

    def test_invalid_width(self):
        with pytest.raises(ValueError, match="width must be positive"):
            wrap_text("hello", 0)

    def test_single_long_word(self):
        result = wrap_text("superlongword", 5)
        assert "superlongword" in result

    def test_empty_string(self):
        assert wrap_text("", 10) == ""


class TestLevenshteinDistance:
    def test_identical(self):
        assert levenshtein_distance("hello", "hello") == 0

    def test_one_insertion(self):
        assert levenshtein_distance("cat", "cats") == 1

    def test_one_deletion(self):
        assert levenshtein_distance("cats", "cat") == 1

    def test_one_substitution(self):
        assert levenshtein_distance("cat", "bat") == 1

    def test_completely_different(self):
        assert levenshtein_distance("abc", "xyz") == 3

    def test_empty_strings(self):
        assert levenshtein_distance("", "") == 0
        assert levenshtein_distance("abc", "") == 3
        assert levenshtein_distance("", "abc") == 3


class TestFindLongestCommonSubstring:
    def test_basic(self):
        assert find_longest_common_substring("abcdef", "zbcdf") == "bcd"

    def test_no_common(self):
        assert find_longest_common_substring("abc", "xyz") == ""

    def test_identical(self):
        assert find_longest_common_substring("hello", "hello") == "hello"

    def test_empty_string(self):
        assert find_longest_common_substring("", "hello") == ""
        assert find_longest_common_substring("hello", "") == ""

    def test_single_char_common(self):
        assert find_longest_common_substring("abc", "xay") == "a"
