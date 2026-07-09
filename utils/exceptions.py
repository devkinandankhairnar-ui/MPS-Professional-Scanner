"""
Custom exceptions for MPS Professional Scanner.
"""


class MPSException(Exception):
    """Base exception for the application."""

    pass


class ConfigurationError(MPSException):
    """Raised when configuration is invalid."""

    pass


class DataDownloadError(MPSException):
    """Raised when market data download fails."""

    pass


class ValidationError(MPSException):
    """Raised when validation fails."""

    pass