"""
Presentation layer for history endpoint.

View responsibilities:
1. Validate query parameters (via serializer)
2. Initialize dependencies (repository, service)
3. Convert validated params to DTO
4. Call service layer
5. Serialize and return response

Principles:
- Minimal logic (no business rules)
- Dependency injection
- Clean separation from business logic
"""
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from ..serializers import HistoryRequestSerializer, HistoryItemSerializer
from ..services import HistoryService
from ..repositories import SubmissionRepository
from ..dto import HistoryFilterDTO


class HistoryView(APIView):
    """
    Retrieve filtered submission history.

    Endpoint: GET /api/history?date=2025-05-01&first_name=John&last_name=Doe

    Query parameters:
    - date (required): Filter submissions with date <= this value
    - first_name (optional): Filter by first name
    - last_name (optional): Filter by last name

    Response:
    {
        "results": [
            {
                "date": "2025-05-01",
                "first_name": "John",
                "last_name": "Doe",
                "count": 5
            },
            ...
        ],
        "total": 42
    }
    """

    def get(self, request):
        """
        Get filtered history of submissions.

        Steps:
        1. Validate query parameters
        2. Create dependencies (DI)
        3. Convert to DTO
        4. Call service
        5. Serialize and return response
        """
        # Step 1: Validate query parameters
        serializer = HistoryRequestSerializer(data=request.query_params)
        if not serializer.is_valid():
            return Response(
                serializer.errors,
                status=status.HTTP_400_BAD_REQUEST
            )

        # Step 2: Dependency Injection
        repository = SubmissionRepository()
        service = HistoryService(repository)

        # Step 3: Convert validated params to DTO
        filter_dto = HistoryFilterDTO(
            date=serializer.validated_data['date'],
            first_name=serializer.validated_data.get('first_name'),
            last_name=serializer.validated_data.get('last_name')
        )

        # Step 4: Call business logic
        result = service.get_history(filter_dto, limit=10)

        # Step 5: Serialize response
        items_serializer = HistoryItemSerializer(result['results'], many=True)

        return Response({
            "results": items_serializer.data,
            "total": result['total']
        }, status=status.HTTP_200_OK)
