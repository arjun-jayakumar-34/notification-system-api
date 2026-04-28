from .constants import NOTIFICATION_TYPES


def validate_notification(notification_type, recipient, message):
    if not recipient or not message or not notification_type:
        raise ValueError("recipient, message, and type are required")

    if notification_type not in NOTIFICATION_TYPES:
        raise ValueError("type must be either 'email' or 'in_app'")


def process_notification(notification_type, recipient, message):
    validate_notification(notification_type, recipient, message)

    print("=== Notification Triggered ===")

    if notification_type == "email":
        print("Simulating EMAIL send...")
    elif notification_type == "in_app":
        print("Simulating IN-APP notification...")
    else:
        raise ValueError("Unsupported notification type")

    print(f"Recipient : {recipient}")
    print(f"Message   : {message}")
    print("==============================")