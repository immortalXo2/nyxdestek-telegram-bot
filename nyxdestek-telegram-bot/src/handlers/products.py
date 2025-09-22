from telegram import InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import CallbackContext, CommandHandler, CallbackQueryHandler
from telegram import Update
import json

# Load product data from JSON file
def load_products():
    with open('src/data/products.json', 'r', encoding='utf-8') as file:
        return json.load(file)

# Command to start the bot and show the welcome message
def start(update: Update, context: CallbackContext):
    update.message.reply_text("Hoş geldiniz! Ürünlerimizi görmek için /products komutunu kullanabilirsiniz.")

# Command to display the list of products
def products(update: Update, context: CallbackContext):
    products = load_products()
    keyboard = []
    
    for product in products:
        button = InlineKeyboardButton(f"Satın Al: {product['name']}", callback_data=f"buy_{product['id']}")
        keyboard.append([button])
    
    reply_markup = InlineKeyboardMarkup(keyboard)
    update.message.reply_text("Ürünlerimiz:", reply_markup=reply_markup)

# Handle the "Buy" button action
def buy_product(update: Update, context: CallbackContext):
    query = update.callback_query
    query.answer()
    
    product_id = query.data.split("_")[1]
    products = load_products()
    
    for product in products:
        if product['id'] == product_id:
            query.edit_message_text(text=f"{product['name']} - {product['description']}\nFiyat: {product['price']} TL\nÖdeme için lütfen IBAN bilgisi isteyin.")
            break

# Register handlers
def register_handlers(dispatcher):
    dispatcher.add_handler(CommandHandler("start", start))
    dispatcher.add_handler(CommandHandler("products", products))
    dispatcher.add_handler(CallbackQueryHandler(buy_product, pattern=r"buy_\d+"))