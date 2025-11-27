from rest_framework import serializers


class HomeSerializer(serializers.Serializer):
    """Serializer for API home/root endpoint."""

    message = serializers.CharField(help_text="Welcome message")
    version = serializers.CharField(help_text="API version")
    endpoints = serializers.DictField(
        help_text="Available API endpoints with descriptions"
    )


class HealthCheckSerializer(serializers.Serializer):
    """Serializer for health check response."""

    status = serializers.CharField(help_text="Health status of the application")
    timestamp = serializers.DateTimeField(help_text="Current server timestamp")
    version = serializers.CharField(help_text="API version")


class MessageSerializer(serializers.Serializer):
    """Example message serializer."""

    message = serializers.CharField(
        max_length=200, help_text="Message content", required=True
    )
    created_at = serializers.DateTimeField(
        help_text="Message creation timestamp", read_only=True
    )
