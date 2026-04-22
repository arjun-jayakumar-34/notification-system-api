from rest_framework.decorators import api_view
from rest_framework.response import Response

@api_view(['POST'])
def test_api(request):
    data = request.data

    recipient = data.get("recipient")
    message = data.get("message")
    notification_type = data.get("type")

    return Response({
        "recipient": recipient,
        "message": message,
        "type": notification_type
    })