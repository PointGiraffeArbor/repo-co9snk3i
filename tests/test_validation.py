"""Comprehensive tests for validation module."""

import pytest

from src.validation import (
    validate_credit_card,
    validate_date,
    validate_ip_address,
    validate_json_schema,
    validate_length,
    validate_password,
    validate_phone,
    validate_range,
    validate_url,
)


class TestValidateRange:
    def test_within_range(self):
        assert validate_range(5, 1, 10) is True

    def test_at_boundaries(self):
        assert validate_range(1, 1, 10) is True
        assert validate_range(10, 1, 10) is True

    def test_below_range(self):
        assert validate_range(0, 1, 10) is False

    def test_above_range(self):
        assert validate_range(11, 1, 10) is False

    def test_float_values(self):
        assert validate_range(3.5, 1.0, 5.0) is True


class TestValidateLength:
    def test_valid_length(self):
        assert validate_length("hello", min_len=1, max_len=10) is True

    def test_too_short(self):
        assert validate_length("hi", min_len=5) is False

    def test_too_long(self):
        assert validate_length("hello world", max_len=5) is False

    def test_no_max(self):
        assert validate_length("any length string", min_len=0) is True

    def test_exact_boundaries(self):
        assert validate_length("abc", min_len=3, max_len=3) is True

    def test_empty_string(self):
        assert validate_length("", min_len=0) is True
        assert validate_length("", min_len=1) is False


class TestValidatePassword:
    def test_strong_password(self):
        is_valid, issues = validate_password("Str0ng!Pass")
        assert is_valid is True
        assert issues == []

    def test_too_short(self):
        is_valid, issues = validate_password("Ab1!")
        assert is_valid is False
        assert any("8 characters" in i for i in issues)

    def test_no_uppercase(self):
        is_valid, issues = validate_password("lowercase1!")
        assert is_valid is False
        assert any("uppercase" in i for i in issues)

    def test_no_lowercase(self):
        is_valid, issues = validate_password("UPPERCASE1!")
        assert is_valid is False
        assert any("lowercase" in i for i in issues)

    def test_no_digit(self):
        is_valid, issues = validate_password("NoDigit!!")
        assert is_valid is False
        assert any("digit" in i for i in issues)

    def test_no_special_char(self):
        is_valid, issues = validate_password("NoSpecial1")
        assert is_valid is False
        assert any("special" in i for i in issues)

    def test_multiple_issues(self):
        is_valid, issues = validate_password("weak")
        assert is_valid is False
        assert len(issues) >= 3


class TestValidateUrl:
    def test_valid_http(self):
        assert validate_url("http://example.com") is True

    def test_valid_https(self):
        assert validate_url("https://example.com") is True

    def test_valid_with_path(self):
        assert validate_url("https://example.com/path/to/page") is True

    def test_invalid_no_scheme(self):
        assert validate_url("example.com") is False

    def test_invalid_scheme(self):
        assert validate_url("ftp://example.com") is False

    def test_empty_string(self):
        assert validate_url("") is False


class TestValidateIpAddress:
    def test_valid_ip(self):
        assert validate_ip_address("192.168.1.1") is True

    def test_valid_boundary(self):
        assert validate_ip_address("0.0.0.0") is True
        assert validate_ip_address("255.255.255.255") is True

    def test_invalid_out_of_range(self):
        assert validate_ip_address("256.1.1.1") is False

    def test_invalid_negative(self):
        assert validate_ip_address("-1.0.0.0") is False

    def test_invalid_too_few_parts(self):
        assert validate_ip_address("192.168.1") is False

    def test_invalid_non_numeric(self):
        assert validate_ip_address("abc.def.ghi.jkl") is False

    def test_invalid_leading_zeros(self):
        assert validate_ip_address("01.01.01.01") is False


class TestValidateDate:
    def test_valid_date(self):
        assert validate_date("2024-01-15") is True

    def test_invalid_date(self):
        assert validate_date("2024-13-01") is False

    def test_invalid_format(self):
        assert validate_date("01/15/2024") is False

    def test_custom_format(self):
        assert validate_date("15/01/2024", fmt="%d/%m/%Y") is True

    def test_empty_string(self):
        assert validate_date("") is False


class TestValidateCreditCard:
    def test_valid_card(self):
        assert validate_credit_card("4532015112830366") is True

    def test_valid_with_spaces(self):
        assert validate_credit_card("4532 0151 1283 0366") is True

    def test_valid_with_dashes(self):
        assert validate_credit_card("4532-0151-1283-0366") is True

    def test_invalid_number(self):
        assert validate_credit_card("1234567890123456") is False

    def test_non_digit(self):
        assert validate_credit_card("abcdefghijklm") is False

    def test_too_short(self):
        assert validate_credit_card("123456") is False

    def test_too_long(self):
        assert validate_credit_card("12345678901234567890") is False


class TestValidatePhone:
    def test_valid_10_digit(self):
        assert validate_phone("5551234567") is True

    def test_valid_with_dashes(self):
        assert validate_phone("555-123-4567") is True

    def test_valid_with_parens(self):
        assert validate_phone("(555) 123-4567") is True

    def test_valid_with_country_code(self):
        assert validate_phone("+1 555-123-4567") is True

    def test_valid_with_leading_1(self):
        assert validate_phone("1-555-123-4567") is True

    def test_invalid_too_short(self):
        assert validate_phone("12345") is False

    def test_invalid_too_long(self):
        assert validate_phone("123456789012345") is False


class TestValidateJsonSchema:
    def test_valid_string(self):
        is_valid, errors = validate_json_schema("hello", {"type": "string"})
        assert is_valid is True
        assert errors == []

    def test_invalid_type(self):
        is_valid, errors = validate_json_schema(123, {"type": "string"})
        assert is_valid is False
        assert len(errors) == 1

    def test_valid_integer(self):
        is_valid, errors = validate_json_schema(42, {"type": "integer"})
        assert is_valid is True

    def test_valid_number(self):
        is_valid, errors = validate_json_schema(3.14, {"type": "number"})
        assert is_valid is True

    def test_valid_boolean(self):
        is_valid, errors = validate_json_schema(True, {"type": "boolean"})
        assert is_valid is True

    def test_valid_list(self):
        is_valid, errors = validate_json_schema([1, 2, 3], {"type": "list"})
        assert is_valid is True

    def test_valid_dict(self):
        is_valid, errors = validate_json_schema({"a": 1}, {"type": "dict"})
        assert is_valid is True

    def test_valid_null(self):
        is_valid, errors = validate_json_schema(None, {"type": "null"})
        assert is_valid is True

    def test_nested_dict_schema(self):
        schema = {
            "type": "dict",
            "properties": {
                "name": {"type": "string"},
                "age": {"type": "integer"},
            },
        }
        data = {"name": "Alice", "age": 30}
        is_valid, errors = validate_json_schema(data, schema)
        assert is_valid is True

    def test_nested_dict_invalid_property(self):
        schema = {
            "type": "dict",
            "properties": {
                "name": {"type": "string"},
                "age": {"type": "integer"},
            },
        }
        data = {"name": "Alice", "age": "thirty"}
        is_valid, errors = validate_json_schema(data, schema)
        assert is_valid is False

    def test_list_items_schema(self):
        schema = {"type": "list", "items": {"type": "integer"}}
        is_valid, errors = validate_json_schema([1, 2, 3], schema)
        assert is_valid is True

    def test_list_items_invalid(self):
        schema = {"type": "list", "items": {"type": "integer"}}
        is_valid, errors = validate_json_schema([1, "two", 3], schema)
        assert is_valid is False

    def test_required_field_missing(self):
        schema = {
            "type": "dict",
            "properties": {
                "name": {"type": "string"},
                "age": {"type": "integer"},
            },
            "required": ["name", "age"],
        }
        data = {"name": "Alice"}
        is_valid, errors = validate_json_schema(data, schema)
        assert is_valid is False
        assert "age: required field missing" in errors[0]

    def test_required_field_error_path_format(self):
        schema = {
            "type": "dict",
            "properties": {
                "user": {
                    "type": "dict",
                    "properties": {
                        "email": {"type": "string"},
                    },
                    "required": ["email"],
                },
            },
        }
        data = {"user": {}}
        is_valid, errors = validate_json_schema(data, schema)
        assert is_valid is False
        assert "user.email: required field missing" in errors[0]

    def test_empty_list_with_items_schema(self):
        schema = {"type": "list", "items": {"type": "integer"}}
        is_valid, errors = validate_json_schema([], schema)
        assert is_valid is True
        assert errors == []

    def test_unknown_type_in_schema(self):
        is_valid, errors = validate_json_schema("hello", {"type": "unknown"})
        assert is_valid is True

    def test_nested_path_in_error(self):
        schema = {
            "type": "dict",
            "properties": {
                "user": {
                    "type": "dict",
                    "properties": {
                        "name": {"type": "string"},
                    },
                },
            },
        }
        data = {"user": {"name": 123}}
        is_valid, errors = validate_json_schema(data, schema)
        assert is_valid is False
        assert "user.name" in errors[0]
