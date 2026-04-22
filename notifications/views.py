from datetime import datetime, timezone

from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
import logging

logger = logging.getLogger(__name__)

@api_view(['POST'])
def test_api(request):
    data = request.data

    recipient = data.get("recipient")
    message = data.get("message")
    notification_type = data.get("type")
    try:
        # Required fields check
        if not recipient or not message or not notification_type:
            return Response(
                {"error": "recipient, message, and type are required"},
                status=status.HTTP_400_BAD_REQUEST
            )

        # Allowed type check
        if notification_type not in ["email", "in-app"]:
            return Response(
                {"error": "type must be either 'email' or 'in-app'"},
                status=status.HTTP_400_BAD_REQUEST
            )

        print("=== Notification Triggered ===")
        if notification_type == "email":
            print("Simulating EMAIL send...")
        elif notification_type == "in-app":
            print("Simulating IN-APP notification...")
        else:
            print("Unknown notification type")
        print(f"Recipient : {recipient}")
        print(f"Message   : {message}")
        print("==============================")

        return Response({
            "status": "processed",
            "recipient": recipient,
            "type": notification_type,
            "timestamp": datetime.now(timezone.utc).isoformat()
        })
    except Exception as e:
        logger.error(f"Error processing notification: {str(e)}")

        return Response(
            {"error": "Internal server error"},
            status=500
        )