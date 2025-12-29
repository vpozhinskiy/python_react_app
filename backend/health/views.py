from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.db import connection


class HealthCheckView(APIView):
    """
    Health check endpoint for Docker healthcheck.
    Verifies database connectivity.
    """

    def get(self, request):
        """
        Check application health status.

        Returns:
            200 OK if healthy (database is accessible)
            503 Service Unavailable if unhealthy
        """
        try:
            # Test database connection
            with connection.cursor() as cursor:
                cursor.execute("SELECT 1")

            return Response(
                {"status": "healthy", "database": "connected"},
                status=status.HTTP_200_OK
            )
        except Exception as e:
            return Response(
                {"status": "unhealthy", "database": "disconnected", "error": str(e)},
                status=status.HTTP_503_SERVICE_UNAVAILABLE
            )
