"""Tests for binary conversion module."""

import pytest
import binary


def test_correct_conversion():
    """Test correct conversion."""
    assert binary.to_binary(0) == "0"
    assert binary.to_binary(10) == "1010"
    assert binary.to_binary(100) == "1100100"


def test_out_of_range():
    """Test out of range."""
    with pytest.raises(ValueError):
        binary.to_binary(-1)
    with pytest.raises(ValueError):
        binary.to_binary(101)


def test_not_natural_number():
    """Test not natural number."""
    with pytest.raises(ValueError):
        binary.to_binary(1.5)
