
class GradebookError(Exception):
    """Base exception for gradebook errors."""
    pass


class RecordFormatError(GradebookError):
    """Raised when a record has an invalid format."""
    pass


class ScoreRangeError(RecordFormatError):
    """Raised when a score is outside the allowed range."""

    def __init__(self, payload, message="Score must be between 0 and 100"):
        self.payload = payload
        super().__init__(message)
