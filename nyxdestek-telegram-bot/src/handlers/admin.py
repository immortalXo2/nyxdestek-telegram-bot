from telegram import Update
from telegram.ext import CommandHandler, CallbackContext

# Admin commands
ADMIN_ID = '5228225912'  # Replace with your actual admin ID

def admin_start(update: Update, context: CallbackContext) -> None:
    update.message.reply_text("Admin panel is now active.")

def block_user(update: Update, context: CallbackContext) -> None:
    if str(update.message.from_user.id) == ADMIN_ID:
        user_id = context.args[0]
        # Logic to block the user
        update.message.reply_text(f"User {user_id} has been blocked.")
    else:
        update.message.reply_text("You are not authorized to use this command.")

def unblock_user(update: Update, context: CallbackContext) -> None:
    if str(update.message.from_user.id) == ADMIN_ID:
        user_id = context.args[0]
        # Logic to unblock the user
        update.message.reply_text(f"User {user_id} has been unblocked.")
    else:
        update.message.reply_text("You are not authorized to use this command.")

def admin_commands(dispatcher):
    dispatcher.add_handler(CommandHandler("admin_start", admin_start))
    dispatcher.add_handler(CommandHandler("block_user", block_user))
    dispatcher.add_handler(CommandHandler("unblock_user", unblock_user))