"""
Presentation layer for submission endpoint.

View responsibilities:
1. Validate request data (via serializer)
2. Initialize dependencies (repository, service)
3. Convert validated data to DTO
4. Call service layer
5. Format and return response

Principles:
- Minimal logic (no business rules)
- Dependency injection
- Clean separation from business logic
"""
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from ..serializers import SubmissionRequestSerializer
from ..services import SubmissionService
from ..repositories import SubmissionRepository
from ..dto import SubmissionDTO


class SubmissionView(APIView):
    """
    Handle form submission requests.

    Endpoint: POST /api/submit

    Request body:
    {
        "date": "2025-05-01",
        "first_name": "John",
        "last_name": "Doe"
    }

    Response (success):
    {
        "success": true
    }

    Response (validation error):
    {
        "success": false,
        "error": {
            "first_name": ["No whitespace in first name is allowed"]
        }
    }
    """

    def post(self, request):
        """
        Process form submission.

        Steps:
        1. Validate request data
        2. Create dependencies (DI)
        3. Convert to DTO
        4. Call service
        5. Return response
        """
        # Step 1: Validate input data
        serializer = SubmissionRequestSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(
                {"success": False, "error": serializer.errors},
                status=status.HTTP_400_BAD_REQUEST
            )

        # Step 2: Dependency Injection
        repository = SubmissionRepository()
        service = SubmissionService(repository)

        # Step 3: Convert validated data to DTO
        dto = SubmissionDTO(
            date=serializer.validated_data['date'],
            first_name=serializer.validated_data['first_name'],
            last_name=serializer.validated_data['last_name']
        )

        # Step 4: Call business logic
        result = service.submit(dto)

        # Step 5: Format response
        if result['success']:
            return Response(result, status=status.HTTP_200_OK)
        else:
            return Response(result, status=status.HTTP_400_BAD_REQUEST)
