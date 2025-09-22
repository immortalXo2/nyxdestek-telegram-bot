from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import CallbackContext

# IBAN information
IBAN_INFO = "IBAN: TR123456789012345678901234"

# Function to send IBAN information
def send_iban(update: Update, context: CallbackContext) -> None:
    update.message.reply_text(IBAN_INFO)

# Function to request payment receipt from the user
def request_receipt(update: Update, context: CallbackContext) -> None:
    update.message.reply_text("Lütfen ödemenizin dekontunu gönderin.")

# Function to notify admin about the payment
def notify_admin(update: Update, context: CallbackContext, user_info: dict) -> None:
    admin_chat_id = 'YOUR_ADMIN_CHAT_ID'  # Replace with your admin chat ID
    payment_details = f"Yeni ödeme alındı:\nKullanıcı: {user_info['username']}\nMiktar: {user_info['amount']}"
    context.bot.send_message(chat_id=admin_chat_id, text=payment_details)