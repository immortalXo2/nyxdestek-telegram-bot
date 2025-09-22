import json
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import CallbackContext

# Function to create a support ticket
def create_support_ticket(update: Update, context: CallbackContext):
    user = update.effective_user
    ticket_message = f"Yeni destek talebi:\nKullanıcı: {user.first_name} {user.last_name}\nKullanıcı ID: {user.id}"
    # Here you would typically send this message to an admin or log it
    context.bot.send_message(chat_id='ADMIN_CHAT_ID', text=ticket_message)
    context.bot.send_message(chat_id=user.id, text="Destek talebiniz alınmıştır. En kısa sürede sizinle iletişime geçilecektir.")

# Function to display FAQs
def show_faq(update: Update, context: CallbackContext):
    with open('src/data/faq.json', 'r') as faq_file:
        faqs = json.load(faq_file)
    
    faq_message = "Sıkça Sorulan Sorular:\n"
    for question, answer in faqs.items():
        faq_message += f"Q: {question}\nA: {answer}\n\n"
    
    context.bot.send_message(chat_id=update.effective_chat.id, text=faq_message)

# Function to facilitate live chat (placeholder)
def live_chat(update: Update, context: CallbackContext):
    context.bot.send_message(chat_id=update.effective_chat.id, text="Canlı destek için lütfen bekleyin...")
    # Logic for live chat would go here

# Add more functions as needed for support handling