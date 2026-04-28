from datetime import datetime, timezone

from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
import logging
from .services import process_notification

logger = logging.getLogger(__name__)

@api_view(['POST'])
def test_api(request):
    data = request.data

    recipient = data.get("recipient")
    message = data.get("message")
    notification_type = data.get("type")
    try:
        
        process_notification(notification_type, recipient, message)

        return Response({
            "status": "processed",
            "recipient": recipient,
            "type": notification_type,
            "timestamp": datetime.now(timezone.utc).isoformat()
        })
    except ValueError as e:
        return Response(
            {"error": str(e)},
            status=status.HTTP_400_BAD_REQUEST
        )

    except Exception as e:
        logger.error(f"Error processing notification: {str(e)}")

        return Response(
            {"error": "Internal server error"},
            status=500
        )