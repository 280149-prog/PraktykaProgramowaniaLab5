"""Binary conversion module."""


def to_binary(n) -> str:
    """Convert natural number (0-100) to binary string."""
    if not isinstance(n, int):
        raise ValueError("Number must be a natural number.")
    if n < 0 or n > 100:
        raise ValueError("Number must be between 0 and 100.")
    return bin(n)[2:]
