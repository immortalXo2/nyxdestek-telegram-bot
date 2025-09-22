def format_message(text):
    return f"*{text}*"

def handle_error(error):
    return f"An error occurred: {str(error)}"

def extract_user_info(user):
    return {
        "id": user.id,
        "username": user.username,
        "first_name": user.first_name,
        "last_name": user.last_name
    }

def is_admin(user_id, admin_ids):
    return user_id in admin_ids

def validate_payment_info(payment_info):
    required_fields = ['amount', 'iban', 'user_id']
    return all(field in payment_info for field in required_fields)