import logging
from datetime import datetime

from drf_spectacular.utils import extend_schema
from rest_framework import status
from rest_framework.response import Response
from rest_framework.reverse import reverse
from rest_framework.views import APIView

from .serializers import (HealthCheckSerializer, HomeSerializer,
                          MessageSerializer)

logger = logging.getLogger(__name__)


class HomeView(APIView):
    """
    API root endpoint providing information about available endpoints.
    """

    permission_classes = []

    @extend_schema(
        summary="API Home",
        description="Get information about the API and available endpoints",
        responses={200: HomeSerializer},
        tags=["Home"],
    )
    def get(self, request):
        """Return API information and available endpoints."""
        logger.info("API home requested")

        data = {
            "message": "Welcome to Django Boilerplate API",
            "version": "1.0.0",
            "endpoints": {
                "home": reverse("api-home", request=request),
                "health": reverse("health-check", request=request),
                "messages": reverse("messages", request=request),
                "documentation": {
                    "swagger": reverse("swagger-ui", request=request),
                    "redoc": reverse("redoc", request=request),
                    "schema": reverse("schema", request=request),
                },
            },
        }

        serializer = HomeSerializer(data)
        return Response(serializer.data, status=status.HTTP_200_OK)


class HealthCheckView(APIView):
    """
    Health check endpoint to verify API is running.
    """

    permission_classes = []

    @extend_schema(
        summary="Health Check",
        description="Check if the API is running and healthy",
        responses={200: HealthCheckSerializer},
        tags=["Health"],
    )
    def get(self, request):
        """Return health status of the API."""
        logger.info("Health check requested")

        data = {
            "status": "healthy",
            "timestamp": datetime.now(),
            "version": "1.0.0",
        }

        serializer = HealthCheckSerializer(data)
        return Response(serializer.data, status=status.HTTP_200_OK)


class ExampleMessageView(APIView):
    """
    Example API endpoint demonstrating POST request.
    """

    @extend_schema(
        summary="Create Message",
        description="Example endpoint to create a message",
        request=MessageSerializer,
        responses={201: MessageSerializer},
        tags=["Examples"],
    )
    def post(self, request):
        """Create a new message."""
        serializer = MessageSerializer(data=request.data)

        if serializer.is_valid():
            logger.info(f"Message created: {serializer.validated_data['message']}")

            # Add timestamp
            response_data = {
                **serializer.validated_data,
                "created_at": datetime.now(),
            }

            return Response(response_data, status=status.HTTP_201_CREATED)

        logger.warning(f"Invalid message data: {serializer.errors}")
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @extend_schema(
        summary="List Messages",
        description="Example endpoint to list messages",
        responses={200: MessageSerializer(many=True)},
        tags=["Examples"],
    )
    def get(self, request):
        """Get list of example messages."""
        logger.info("Messages list requested")

        # Example data
        messages = [
            {"message": "Hello, World!", "created_at": datetime.now()},
            {"message": "Welcome to the API", "created_at": datetime.now()},
        ]

        serializer = MessageSerializer(messages, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
