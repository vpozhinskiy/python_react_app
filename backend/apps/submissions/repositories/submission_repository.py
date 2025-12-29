"""
Repository layer for Submission entity.

Encapsulates all database access logic:
- Query construction and optimization
- Complex filtering and aggregation
- Data mapping between DTOs and models

Principles:
- Single Responsibility: Only database operations
- No business logic
- Works with DTOs for layer isolation
"""
from typing import List, Optional

from ..models import Submission
from ..dto import SubmissionDTO, HistoryFilterDTO, HistoryItemDTO


class SubmissionRepository:
    """
    Repository for managing Submission data access.

    Encapsulates all SQL queries and ORM operations for the Submission model.
    """

    def save(self, dto: SubmissionDTO) -> Submission:
        """
        Save a new submission to the database.

        Args:
            dto: SubmissionDTO containing the data to save

        Returns:
            Submission: The created model instance
        """
        submission = Submission.objects.create(
            date=dto.date,
            first_name=dto.first_name,
            last_name=dto.last_name
        )
        return submission

    def get_filtered_history(
        self,
        filter_dto: HistoryFilterDTO,
        limit: int = 10
    ) -> List[HistoryItemDTO]:
        """
        Get history of submissions with filtering and count calculation.

        Implements complex business requirement:
        - Filter by date (<=)
        - Optional filter by first_name and last_name
        - Sort by date DESC, first_name, last_name
        - Calculate count of previous submissions with same name combination
        - Limit results to top N

        Args:
            filter_dto: Filtering criteria
            limit: Maximum number of results to return

        Returns:
            List of HistoryItemDTO with count field populated
        """
        # Build base queryset
        queryset = Submission.objects.filter(date__lte=filter_dto.date)

        # Apply optional filters
        if filter_dto.first_name:
            queryset = queryset.filter(first_name=filter_dto.first_name)

        if filter_dto.last_name:
            queryset = queryset.filter(last_name=filter_dto.last_name)

        # Apply ordering: date DESC, first_name ASC, last_name ASC
        queryset = queryset.order_by('-date', 'first_name', 'last_name')

        # Limit results
        submissions = queryset[:limit]

        # Calculate count for each submission
        # Count = number of submissions with same (first_name, last_name) and date < current.date
        results = []
        for submission in submissions:
            count = Submission.objects.filter(
                first_name=submission.first_name,
                last_name=submission.last_name,
                date__lt=submission.date
            ).count()

            results.append(HistoryItemDTO(
                id=submission.id,
                date=submission.date,
                first_name=submission.first_name,
                last_name=submission.last_name,
                count=count
            ))

        return results

    def get_total_count(self, filter_dto: HistoryFilterDTO) -> int:
        """
        Get total count of submissions matching the filter.

        Used for pagination metadata.

        Args:
            filter_dto: Filtering criteria

        Returns:
            int: Total number of matching submissions
        """
        queryset = Submission.objects.filter(date__lte=filter_dto.date)

        if filter_dto.first_name:
            queryset = queryset.filter(first_name=filter_dto.first_name)

        if filter_dto.last_name:
            queryset = queryset.filter(last_name=filter_dto.last_name)

        return queryset.count()

    def get_unique_first_names(self) -> List[str]:
        """
        Get all unique first names from submissions.

        Used for populating filter dropdowns.

        Returns:
            List of unique first names, sorted alphabetically
        """
        return list(
            Submission.objects
            .values_list('first_name', flat=True)
            .distinct()
            .order_by('first_name')
        )

    def get_unique_last_names(self) -> List[str]:
        """
        Get all unique last names from submissions.

        Used for populating filter dropdowns.

        Returns:
            List of unique last names, sorted alphabetically
        """
        return list(
            Submission.objects
            .values_list('last_name', flat=True)
            .distinct()
            .order_by('last_name')
        )

    def find_by_id(self, submission_id: int) -> Optional[Submission]:
        """
        Find a submission by its ID.

        Args:
            submission_id: Primary key of the submission

        Returns:
            Submission instance or None if not found
        """
        try:
            return Submission.objects.get(id=submission_id)
        except Submission.DoesNotExist:
            return None

    def delete(self, submission_id: int) -> bool:
        """
        Delete a submission by ID.

        Args:
            submission_id: Primary key of the submission to delete

        Returns:
            bool: True if deleted, False if not found
        """
        try:
            submission = Submission.objects.get(id=submission_id)
            submission.delete()
            return True
        except Submission.DoesNotExist:
            return False
