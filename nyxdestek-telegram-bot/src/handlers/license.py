from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import CallbackContext
import json

# Load licenses from the JSON file
def load_licenses():
    with open('src/data/licenses.json', 'r') as file:
        return json.load(file)

# Save licenses to the JSON file
def save_licenses(licenses):
    with open('src/data/licenses.json', 'w') as file:
        json.dump(licenses, file)

# Send license code to the user
def send_license(update: Update, context: CallbackContext, user_id: str):
    licenses = load_licenses()
    if user_id in licenses and licenses[user_id]['status'] == 'active':
        license_code = licenses[user_id]['code']
        update.message.reply_text(f"Your license code: {license_code}")
    else:
        update.message.reply_text("No active license found for your account.")

# Admin function to define and distribute license codes
def define_license(update: Update, context: CallbackContext):
    if update.message.from_user.id == context.bot_data['admin_id']:
        user_id = context.args[0]
        license_code = context.args[1]
        licenses = load_licenses()
        licenses[user_id] = {'code': license_code, 'status': 'active'}
        save_licenses(licenses)
        update.message.reply_text(f"License code {license_code} assigned to user {user_id}.")
    else:
        update.message.reply_text("You are not authorized to perform this action.")