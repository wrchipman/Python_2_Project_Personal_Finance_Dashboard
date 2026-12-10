"""Exception hierarchy for the Personal Finance Dashboard.

All custom exceptions raised anywhere in the dashboard package inherit
from DashboardError, so callers can catch every application error with
one handler. Specific subclasses are added in Lesson 15.
"""


class DashboardError(Exception):
    """Base class for all Personal Finance Dashboard application errors."""
