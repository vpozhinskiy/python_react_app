"""
Service layer for submission history retrieval.

Contains business logic:
- Orchestrating history queries
- Providing filter options
- Aggregating data from repository

Principles:
- Receives repository via dependency injection
- Minimal logic (mainly orchestration)
- Returns structured data for presentation layer
"""
from typing import Dict, Any, List

from ..dto import HistoryFilterDTO
from ..repositories.submission_repository import SubmissionRepository


class HistoryService:
    """
    Service for managing submission history operations.

    Responsible for:
    - Retrieving filtered history
    - Providing filter options (unique names)
    - Orchestrating repository calls
    """

    def __init__(self, repository: SubmissionRepository):
        """
        Initialize service with repository dependency.

        Args:
            repository: SubmissionRepository instance for data access
        """
        self.repository = repository

    def get_history(
        self,
        filter_dto: HistoryFilterDTO,
        limit: int = 10
    ) -> Dict[str, Any]:
        """
        Get filtered submission history.

        Retrieves submissions matching the filter criteria with count calculations.

        Args:
            filter_dto: Filter criteria (date, optional first_name, last_name)
            limit: Maximum number of results to return (default 10)

        Returns:
            dict: {
                "results": List[HistoryItemDTO],
                "total": int
            }
        """
        # Get filtered results with counts
        results = self.repository.get_filtered_history(filter_dto, limit)

        # Get total count for pagination/display
        total = self.repository.get_total_count(filter_dto)

        return {
            "results": results,
            "total": total
        }

    def get_filter_options(self) -> Dict[str, List[str]]:
        """
        Get available filter options for the UI.

        Retrieves all unique first names and last names for dropdown filters.

        Returns:
            dict: {
                "first_names": List[str],
                "last_names": List[str]
            }
        """
        first_names = self.repository.get_unique_first_names()
        last_names = self.repository.get_unique_last_names()

        return {
            "first_names": first_names,
            "last_names": last_names
        }
