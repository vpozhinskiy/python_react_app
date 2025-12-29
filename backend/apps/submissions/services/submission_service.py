"""
Service layer for submission processing.

Contains business logic:
- Validation rules (no whitespace in names)
- Simulating processing delay (0-3 seconds)
- Orchestrating repository operations

Principles:
- Receives repository via dependency injection
- Pure business logic, no HTTP/Django specifics
- Returns data structures, not HTTP responses
"""
import time
import random
from typing import Dict, Any, List

from ..dto import SubmissionDTO
from ..repositories.submission_repository import SubmissionRepository


class SubmissionService:
    """
    Service for handling submission business logic.

    Responsible for:
    - Validating submission data according to business rules
    - Simulating processing delay
    - Saving valid submissions via repository
    """

    def __init__(self, repository: SubmissionRepository):
        """
        Initialize service with repository dependency.

        Args:
            repository: SubmissionRepository instance for data access
        """
        self.repository = repository

    def submit(self, dto: SubmissionDTO) -> Dict[str, Any]:
        """
        Process a form submission.

        Business logic:
        1. Validate data (no whitespace in names)
        2. Simulate random delay (0-3 seconds)
        3. Save to database if valid

        Args:
            dto: SubmissionDTO containing form data

        Returns:
            dict: {"success": True} on success
                  {"success": False, "error": {...}} on validation error
        """
        # Step 1: Business validation
        errors = self._validate(dto)
        if errors:
            return {
                "success": False,
                "error": errors
            }

        # Step 2: Simulate processing delay (business requirement)
        delay = random.uniform(0, 3)
        time.sleep(delay)

        # Step 3: Save via repository
        self.repository.save(dto)

        return {"success": True}

    def _validate(self, dto: SubmissionDTO) -> Dict[str, List[str]]:
        """
        Validate submission data according to business rules.

        Business rules:
        - first_name must not contain whitespace
        - last_name must not contain whitespace

        Args:
            dto: SubmissionDTO to validate

        Returns:
            dict: Empty dict if valid, error dict if invalid
                  Format: {"field_name": ["error message"]}
        """
        errors = {}

        # Validate first_name
        if ' ' in dto.first_name:
            errors['first_name'] = ["No whitespace in first name is allowed"]

        # Validate last_name
        if ' ' in dto.last_name:
            errors['last_name'] = ["No whitespace in last name is allowed"]

        return errors
