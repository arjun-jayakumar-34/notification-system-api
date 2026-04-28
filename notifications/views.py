from datetime import datetime, timezone

from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
import logging
from .services import process_notification
import uuid

logger = logging.getLogger(__name__)

@api_view(['POST'])
def test_api(request):
    data = request.data

    recipient = data.get("recipient")
    message = data.get("message")
    notification_type = data.get("type")
    try:
        message_id = str(uuid.uuid4())
        process_notification(notification_type, recipient, message)

        return Response(
            {
            "status": "accepted",
            "message_id": message_id,
            "timestamp": datetime.now(timezone.utc).isoformat()
            },
            status=status.HTTP_202_ACCEPTED
        )
    except ValueError as e:
        return Response(
            {
            "status": "error",
            "message": str(e),
            "timestamp": datetime.now(timezone.utc).isoformat()
            },
            status=status.HTTP_400_BAD_REQUEST
        )

    except Exception as e:
        logger.error(f"Error processing notification: {str(e)}")

        return Response(
            {
            "status": "error",
            "message": "Internal server error",
            "timestamp": datetime.now(timezone.utc).isoformat()
            },
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )