"""
Data Transfer Objects (DTOs) for the submissions app.

DTOs provide:
- Layer isolation (services don't depend on Django models)
- Clear contracts between layers
- Type safety with dataclasses
- Easy testing and mocking
"""
from dataclasses import dataclass
from datetime import date
from typing import Optional


@dataclass
class SubmissionDTO:
    """
    DTO for transferring submission data between layers.

    Used to pass validated submission data from views to services.
    """
    first_name: str
    last_name: str
    date: date


@dataclass
class HistoryFilterDTO:
    """
    DTO for history filter parameters.

    Used to encapsulate filtering criteria for history queries.
    """
    date: date
    first_name: Optional[str] = None
    last_name: Optional[str] = None


@dataclass
class HistoryItemDTO:
    """
    DTO for a single history item with count.

    Represents one submission record with the count of previous submissions
    with the same first_name and last_name combination.
    """
    id: int
    date: date
    first_name: str
    last_name: str
    count: int  # Number of submissions with same name and earlier date
