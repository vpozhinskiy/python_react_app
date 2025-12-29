from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from ..services import HistoryService
from ..repositories import SubmissionRepository


class NamesView(APIView):
    """
    Retrieve unique first and last names for filter dropdowns.

    Endpoint: GET /api/names
    """

    def get(self, request):
        repository = SubmissionRepository()
        service = HistoryService(repository)
        filter_options = service.get_filter_options()

        return Response(filter_options, status=status.HTTP_200_OK)
