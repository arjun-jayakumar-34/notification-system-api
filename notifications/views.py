from datetime import datetime, timezone

from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
import logging
from .models import Notification
from .services import process_notification, validate_notification

logger = logging.getLogger(__name__)

@api_view(['POST'])
def test_api(request):
    data = request.data

    recipient = data.get("recipient")
    message = data.get("message")
    notification_type = data.get("type")
    notification = None
    try:
        validate_notification(notification_type, recipient, message)
        notification = Notification.objects.create(
            recipient=recipient,
            message=message,
            notification_type=notification_type,
        )
        process_notification(notification_type, recipient, message)

        notification.status = "sent"
        notification.save()

        return Response(
            {
            "status": "accepted",
            "message_id": notification.id,
            "timestamp": notification.created_at.isoformat()
            },
            status=status.HTTP_202_ACCEPTED
        )
    except ValueError as e:
        if notification:
            notification.status = "failed"
            notification.save()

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
        if notification:
            notification.status = "failed"
            notification.save()

        return Response(
            {
            "status": "error",
            "message": "Internal server error",
            "timestamp": datetime.now(timezone.utc).isoformat()
            },
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )