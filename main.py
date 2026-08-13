def process_notification(data):
    # some real-looking logic
    if data.get("type") == "email":
        return send_email(data)
    return None
