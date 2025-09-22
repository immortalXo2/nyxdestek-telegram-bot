import os
from dotenv import load_dotenv
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, MessageHandler, ContextTypes, filters

load_dotenv()
BOT_TOKEN = os.getenv("BOT_TOKEN")
ADMIN_ID = int(os.getenv("ADMIN_ID"))

URUNLER = [
    {
        "isim": "NyXTR PC Yazılımı",
        "aciklama": "Gelişmiş ESP, Auto Aim, Misc, Config, Skinchanger gibi özellikler içerir.",
        "fiyat": "1 Hafta: 500 TL\n1 Ay: 800 TL\nSınırsız: 1000 TL veya"
    },
    {
        "isim": "NyXTR Mobil Yazılımı",
        "aciklama": "Mobil cihazlar için optimize edilmiş ESP, Aim, Skinchanger gibi işlevler içerir.",
        "fiyat": "1 Hafta: 500 TL\n1 Ay: 800 TL\nSınırsız: 1000 TL"
    }
]

# Basit bir satın alma geçmişi için:
USER_HISTORY = {}
FEEDBACKS = []
USER_LANG = {}
# Kullanıcı seçimlerini takip etmek için
USER_SELECTIONS = {}

# Kullanıcı destek mesajları için: admin mesajı ile kullanıcıyı eşle
SUPPORT_MAP = {}  # {admin_message_id: user_id}

LANGS = {
    "tr": {
        "welcome": "👋 *NYXDESTEK'e Hoş Geldiniz!*",
        "menu": "Aşağıdan bir seçenek seçebilirsiniz:",
        "pc_btn": "🖥 PC Yazılımı",
        "mobile_btn": "📱 Mobil Yazılımı",
        "pay_btn": "💳 Ödeme",
        "support_btn": "🆘 Destek",
        "back_btn": "🏠 Ana Menü",
        "choose_package": "Lütfen bir paket seçin:",
        "week_btn": "1 Hafta - 500 TL",
        "month_btn": "1 Ay - 800 TL",
        "unlimited_btn": "Sınırsız - 1000 TL",
        "payment_info": "💳 *Ödeme Bilgisi*\n\nIBAN: `TR64 0001 0090 1040 0754 1050 04`\nAd Soyad: ömer acar\n\nÖdeme yaptıysanız dekontunuzu veya fotoğrafını bu sohbete gönderin.\nOnay sonrası key'iniz iletilecektir.",
        "support_text": "🆘 *Destek Talebi*\n\nSorununuzu detaylı şekilde yazın.\nAdmin en kısa sürede dönüş yapacaktır.",
        "commands": (
            "Kullanabileceğiniz komutlar:\n"
            "/panel - Hesap ve satın alma geçmişinizi görüntüleyin\n"
            "/gecmis - Satın alma geçmişinizi listeleyin\n"
            "/feedback <mesaj> - Geri bildirim gönderin\n"
            "/dil tr veya /dil en - Botun dilini değiştirin\n"
            "Destek veya ödeme için menüden ilgili butonları kullanabilirsiniz."
        ),
        "functions_btn": "🛠 Fonksiyonlarımız",
        "proof_btn": "📑 Proof"
    },
    "en": {
        "welcome": "👋 *Welcome to NYXDESTEK!*",
        "menu": "Please choose an option below:",
        "pc_btn": "🖥 PC Software",
        "mobile_btn": "📱 Mobile Software",
        "pay_btn": "💳 Payment",
        "support_btn": "🆘 Support",
        "back_btn": "🏠 Main Menu",
        "choose_package": "Please select a package:",
        "week_btn": "1 Week - 500 TL",
        "month_btn": "1 Month - 800 TL",
        "unlimited_btn": "Unlimited - 1000 TL",
        "payment_info": "💳 *Payment Info*\n\nIBAN: `TR64 0001 0090 1040 0754 1050 04`\nName: ömer acar\n\nAfter payment, please send your receipt or photo here.\nYour key will be sent after approval.",
        "support_text": "🆘 *Support Request*\n\nPlease describe your issue in detail.\nAdmin will respond as soon as possible.",
        "commands": (
            "Available commands:\n"
            "/panel - View your account and purchase history\n"
            "/gecmis - List your purchase history\n"
            "/feedback <message> - Send feedback\n"
            "/dil tr or /dil en - Change bot language\n"
            "For support or payment, use the relevant menu buttons."
        ),
        "functions_btn": "🛠 Our Functions",
        "proof_btn": "📑 Proof"
    }
}

KARSILAMA_GORDU = set()

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    lang = USER_LANG.get(user_id, "tr")
    if user_id not in KARSILAMA_GORDU:
        KARSILAMA_GORDU.add(user_id)
        # Türkçe ve İngilizce için özel rehber
        if lang == "tr":
            rehber = (
                "✅ *Botu ilk kez kullanıyorsunuz!*\n"
                "• Ürün seçmek için menüden bir yazılım seçin.\n"
                "• Satın almak için fiyat butonuna tıklayın.\n"
                "• Ödeme sonrası dekont/fotoğraf gönderin.\n"
                "• Destek için menüden 'Destek' seçin.\n"
                "• Komutlar için aşağıya bakın."
            )
        else:
            rehber = (
                "✅ *You are using the bot for the first time!*\n"
                "• Select a product from the menu.\n"
                "• Click a price button to buy.\n"
                "• After payment, send your receipt/photo here.\n"
                "• For support, use the 'Support' button.\n"
                "• See commands below."
            )
        await update.message.reply_text(rehber, parse_mode="Markdown")
    keyboard = [
        [
            InlineKeyboardButton(LANGS[lang]["pc_btn"], callback_data='pc'),
            InlineKeyboardButton(LANGS[lang]["mobile_btn"], callback_data='mobil')
        ],
        [
            InlineKeyboardButton(LANGS[lang]["pay_btn"], callback_data='odeme'),
            InlineKeyboardButton(LANGS[lang]["support_btn"], callback_data='destek')
        ],
        [
            InlineKeyboardButton(LANGS[lang]["functions_btn"], callback_data='fonksiyonlar'),
            InlineKeyboardButton(LANGS[lang]["proof_btn"], callback_data='proof')
        ]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    text = (
        f"{LANGS[lang]['welcome']}\n\n"
        f"{LANGS[lang]['menu']}\n\n"
        f"{LANGS[lang]['commands']}"
    )
    if update.message:
        await update.message.reply_text(text, reply_markup=reply_markup, parse_mode="Markdown")
    elif update.callback_query:
        await update.callback_query.edit_message_text(text, reply_markup=reply_markup, parse_mode="Markdown")

async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    data = query.data
    lang = USER_LANG.get(query.from_user.id, "tr")

    if data == "pc":
        urun = URUNLER[0]
        msg = (
            f"🖥 *{urun['isim']}*\n"
            f"{urun['aciklama']}\n\n"
            f"{LANGS[lang]['choose_package']}"
        )
        fiyat_butonlari = [
            [InlineKeyboardButton(LANGS[lang]["week_btn"], callback_data='odeme_pc_hafta')],
            [InlineKeyboardButton(LANGS[lang]["month_btn"], callback_data='odeme_pc_ay')],
            [InlineKeyboardButton(LANGS[lang]["unlimited_btn"], callback_data='odeme_pc_sinirsiz')],
            [InlineKeyboardButton(LANGS[lang]["back_btn"], callback_data='menu')]
        ]
        await query.edit_message_text(msg, parse_mode="Markdown", reply_markup=InlineKeyboardMarkup(fiyat_butonlari))
    elif data == "mobil":
        urun = URUNLER[1]
        msg = (
            f"📱 *{urun['isim']}*\n"
            f"{urun['aciklama']}\n\n"
            f"{LANGS[lang]['choose_package']}"
        )
        fiyat_butonlari = [
            [InlineKeyboardButton(LANGS[lang]["week_btn"], callback_data='odeme_mobil_hafta')],
            [InlineKeyboardButton(LANGS[lang]["month_btn"], callback_data='odeme_mobil_ay')],
            [InlineKeyboardButton(LANGS[lang]["unlimited_btn"], callback_data='odeme_mobil_sinirsiz')],
            [InlineKeyboardButton(LANGS[lang]["back_btn"], callback_data='menu')]
        ]
        await query.edit_message_text(msg, parse_mode="Markdown", reply_markup=InlineKeyboardMarkup(fiyat_butonlari))
    elif data.startswith("odeme_pc_") or data.startswith("odeme_mobil_"):
        # Kullanıcının seçimini kaydet
        user_id = query.from_user.id
        if data.startswith("odeme_pc_"):
            product = "PC Yazılımı"
            if "hafta" in data:
                package = "1 Hafta"
                price = "500 TL"
            elif "ay" in data:
                package = "1 Ay"
                price = "800 TL"
            elif "sinirsiz" in data:
                package = "Sınırsız"
                price = "1000 TL"
        else:  # mobil
            product = "Mobil Yazılımı"
            if "hafta" in data:
                package = "1 Hafta"
                price = "500 TL"
            elif "ay" in data:
                package = "1 Ay"
                price = "800 TL"
            elif "sinirsiz" in data:
                package = "Sınırsız"
                price = "1000 TL"
        
        # Seçimi kaydet
        USER_SELECTIONS[user_id] = {
            "product": product,
            "package": package,
            "price": price,
            "selection_text": f"{product} - {package} ({price})"
        }
        
        msg = LANGS[lang]["payment_info"]
        await query.edit_message_text(msg, parse_mode="Markdown", reply_markup=InlineKeyboardMarkup([
            [InlineKeyboardButton(LANGS[lang]["back_btn"], callback_data='menu')]
        ]))
    elif data == "destek":
        msg = LANGS[lang]["support_text"]
        await query.edit_message_text(msg, parse_mode="Markdown", reply_markup=InlineKeyboardMarkup([
            [InlineKeyboardButton(LANGS[lang]["back_btn"], callback_data='menu')]
        ]))
    elif data == "fonksiyonlar":
        msg = (
            "🛠 **Fonksiyonlarımız**\n\n"
            "**Visualization**\n"
            "*ESP, Enable On/Off, Box, Line, Skeleton, Bones bypass [BAN RISK]*\n"
            "*Nickname, Health, Distance, Weapon Name, Weapon Icons, Grenades, Armor, Money*\n"
            "*Enemy Device, Bomb Indicator, Sound Circles, Overlay Radar*\n"
            "*Box type: Stroke/3D/Corner, Line type: Bottom/Center/Top*\n\n"
            "**Other**\n"
            "*Thrown Grenades, Planted Bomb, Dropped Weapons*\n"
            "*Enable On/Off, Name, Icon, Distance*\n"
            "*Sky Color, Hands Viewmodel (x0-1 y0-1 z0-1)*\n"
            "*Hit Marker, Aspect Ratio (0-5)*\n\n"
            "**Auto Aim**\n"
            "*Enable On/Off, RCS, FOV Check, Fire Check, Visible Check, Trigger Bot*\n"
            "*Head/Body/Arms/Legs Scale (1-1.2)*\n"
            "*Smooth (0-1), RCS X/Y (0-1)*\n"
            "*Aim Bone: Head/Body/Arms/Legs, Aim Spirit: None/Distance/Crosshair*\n"
            "*FOV Value (0-600), Silent Aim, Psilent Aim, Y Position*\n\n"
            "**Misc**\n"
            "*Bypass Rage Function, Fire Rate, Infinity Ammo, No Recoil, Wallshot*\n"
            "*One Hit Kill, Infinity Grenades, Fast Detonation/Throw*\n"
            "*No HE/Molotov/Smoke/Flash/Bomb Damage*\n"
            "*Fast Plant/Explosion/Defuse, Plant/Defuse Anywhere*\n"
            "*Bunnyhop (0-5), Crouch Speed (0-1), Strafer, Air Jump, Jump Height (0-50)*\n"
            "*Move Before Time, Opponent Spawnpoint, Anti-AFK Kick*\n"
            "*Buy Anywhere, Set Tab Property: None/Score/Kills/Assists/Death (0-500)*\n"
            "*Fake Lags, Auto Win (host required)*\n\n"
            "**Skinchanger**\n"
            "*Get My Skins, Skin ID to Set*\n\n"
            "**Settings**\n"
            "*Menu Color, Gay Menu, Watermark, Exit, Hide Players Profiles*\n\n"
            "**Configs**\n"
            "*Update, Load, Save, Delete, Create Configs*\n"
        )
        await query.edit_message_text(msg, parse_mode="Markdown", reply_markup=InlineKeyboardMarkup([
            [InlineKeyboardButton(LANGS[lang]["back_btn"], callback_data='menu')]
        ]))
    elif data == "proof":
        msg = (
            "📑 *Kanıtlarımız için resmi Telegram kanalımız:*\n"
            "[Kanıt Kanalı](https://t.me/nyxproof1)"
        )
        await query.edit_message_text(msg, parse_mode="Markdown", reply_markup=InlineKeyboardMarkup([
            [InlineKeyboardButton(LANGS[lang]["back_btn"], callback_data='menu')]
        ]))
    elif data == "menu":
        await start(update, context)

async def handle_dekont(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    if update.message.document or update.message.photo:
        # Kullanıcının seçimini al
        user_selection = USER_SELECTIONS.get(user.id)
        
        if user_selection:
            # Seçimi geçmişe ekle
            USER_HISTORY.setdefault(user.id, []).append(user_selection["selection_text"])
            
            # Admin'e detaylı bilgi gönder
            admin_message = (
                f"🔔 *Yeni Dekont Alındı!*\n\n"
                f"👤 *Kullanıcı:* @{user.username or 'Kullanıcı adı yok'}\n"
                f"🆔 *ID:* `{user.id}`\n"
                f"📦 *Seçilen Ürün:* {user_selection['product']}\n"
                f"⏰ *Paket:* {user_selection['package']}\n"
                f"💰 *Fiyat:* {user_selection['price']}\n\n"
                f"📄 Dekont aşağıda:"
            )
            
            # Önce mesajı gönder
            await context.bot.send_message(
                chat_id=ADMIN_ID,
                text=admin_message,
                parse_mode="Markdown"
            )
            
            # Sonra resmi/dosyayı forward et
            await update.message.forward(chat_id=ADMIN_ID)
            
        else:
            # Eğer seçim yoksa eski sistem
            USER_HISTORY.setdefault(user.id, []).append("Bilinmeyen Ürün")
            await context.bot.send_message(
                chat_id=ADMIN_ID,
                text=f"Kullanıcı: @{user.username or user.id}\nID: {user.id}\nDekont gönderdi (seçim bilgisi bulunamadı).",
            )
            await update.message.forward(chat_id=ADMIN_ID)
        
        await update.message.reply_text("Dekontunuz admin'e iletildi. Onay sonrası key ve indirme bağlantınız gönderilecektir.")
    elif update.message.text:
        sent = await context.bot.send_message(
            chat_id=ADMIN_ID,
            text=f"Kullanıcı: @{user.username or user.id}\nID: {user.id}\nMesaj: {update.message.text}",
        )
        SUPPORT_MAP[sent.message_id] = user.id
        await update.message.reply_text("Mesajınız admin'e iletildi. En kısa sürede dönüş yapılacaktır.")

async def admin_reply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id != ADMIN_ID:
        await update.message.reply_text("Bu komutu sadece admin kullanabilir.")
        return
    try:
        user_id = int(context.args[0])
        # Anahtar mesajı örneği: /cevap 123456789 NYX_859WE7KA4
        reply_text = " ".join(context.args[1:])
        await context.bot.send_message(
            chat_id=user_id,
            text=(
                f"✅ *Ödemeniz onaylandı!*\n"
                f"Anahtarınız: `{reply_text}`\n\n"
                f"🔗 [Yazılımı İndirmek için Tıklayın](https://t.me/+rnbJIkGauLE0YjQ0)\n\n"
                "Herhangi bir sorun olursa destekten yazabilirsiniz."
            ),
            parse_mode="Markdown"
        )
        # Satın alma sonrası feedback isteği
        await context.bot.send_message(
            chat_id=user_id,
            text=(
                "⭐️ *Memnuniyet Anketi*\n\n"
                "Aldığınız hizmetten memnun kaldınız mı?\n"
                "Lütfen 1-5 arası yıldızla puanlayın ve kısa bir yorum yazın.\n"
                "Örnek: 5 Çok memnun kaldım!"
            ),
            parse_mode="Markdown"
        )
        await update.message.reply_text("Anahtar kullanıcıya iletildi.")
    except Exception as e:
        await update.message.reply_text("Yanıt gönderilemedi. Komut: /cevap <kullanıcı_id> <anahtar>")

async def gecmis(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    history = USER_HISTORY.get(user_id, [])
    if history:
        msg = "*Satın Alma Geçmişiniz:*\n" + "\n".join(f"- {item}" for item in history)
    else:
        msg = "Herhangi bir satın alma geçmişiniz yok."
    await update.message.reply_text(msg, parse_mode="Markdown")

async def feedback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = " ".join(context.args)
    if text:
        FEEDBACKS.append((update.effective_user.id, text))
        await update.message.reply_text("Geri bildiriminiz için teşekkürler!")
    else:
        await update.message.reply_text("Lütfen geri bildiriminizi yazın. Örnek: /feedback Çok memnun kaldım.")

async def panel(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    history = USER_HISTORY.get(user_id, [])
    msg = f"*Kullanıcı Paneli*\n\nID: `{user_id}`\n"
    msg += "Satın Alma Geçmişi:\n" + ("\n".join(f"- {item}" for item in history) if history else "Yok")
    await update.message.reply_text(msg, parse_mode="Markdown")

async def dil(update: Update, context: ContextTypes.DEFAULT_TYPE):
    lang = context.args[0] if context.args else "tr"
    if lang in LANGS:
        USER_LANG[update.effective_user.id] = lang
        await update.message.reply_text(f"Dil başarıyla değiştirildi: {lang}")
    else:
        await update.message.reply_text("Geçersiz dil kodu. Örnek: /dil tr veya /dil en")

# Kullanılmamış anahtarlar listesi (örnek)
PC_KEYS = ["NYX_859WE7KA4",]

# --- Kullanıcı Takibi için ---
ALL_USERS = set()
async def track_user(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_user:
        ALL_USERS.add(update.effective_user.id)

async def onayla(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id != ADMIN_ID:
        await update.message.reply_text("Bu komutu sadece admin kullanabilir.")
        return
    try:
        user_id = int(context.args[0])
        history = USER_HISTORY.get(user_id, [])
        # Otomatik anahtar gönderme kaldırıldı. Sadece onay mesajı gönderilecek.
        if "PC Sınırsız" in history:
            msg = (
                f"✅ *Ödemeniz onaylandı!*\n"
                f"🔗 [PC Yazılımını İndirmek için Tıklayın](https://t.me/+rnbJIkGauLE0YjQ0)\n\n"
                "Herhangi bir sorun olursa destekten yazabilirsiniz."
            )
        else:
            msg = (
                f"✅ *Ödemeniz onaylandı!*\n"
                "Herhangi bir sorun olursa destekten yazabilirsiniz."
            )
        await context.bot.send_message(
            chat_id=user_id,
            text=msg,
            parse_mode="Markdown"
        )
        await update.message.reply_text(f"Onay mesajı gönderildi. Anahtarı /cevap komutu ile manuel gönderebilirsiniz.")
    except Exception as e:
        await update.message.reply_text("Yanıt gönderilemedi. Komut: /onayla <kullanıcı_id>")

from telegram.error import TelegramError

# Toplu duyuru komutu
async def duyuru(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id != ADMIN_ID:
        await update.message.reply_text("Bu komutu sadece admin kullanabilir.")
        return
    if not context.args:
        await update.message.reply_text("Kullanım: /duyuru <mesaj>")
        return
    msg = " ".join(context.args)
    success, fail = 0, 0
    for uid in list(ALL_USERS):
        try:
            await context.bot.send_message(chat_id=uid, text=f"📢 {msg}")
            success += 1
        except TelegramError:
            fail += 1
    await update.message.reply_text(f"Duyuru gönderildi. Başarılı: {success}, Hata: {fail}")

# Basit admin paneli
async def adminpanel(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id != ADMIN_ID:
        await update.message.reply_text("Bu komutu sadece admin kullanabilir.")
        return
    total_users = len(ALL_USERS)
    total_sales = sum(len(v) for v in USER_HISTORY.values())
    active_support = 0  # İleride geliştirilebilir
    msg = (
        f"👑 *Admin Paneli*\n\n"
        f"👥 Toplam Kullanıcı: {total_users}\n"
        f"🛒 Toplam Satış: {total_sales}\n"
        f"🆘 Aktif Destek Talebi: {active_support}\n"
        f"\nSon 5 kullanıcı: {list(ALL_USERS)[-5:]}"
    )
    await update.message.reply_text(msg, parse_mode="Markdown")

app = ApplicationBuilder().token(BOT_TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CallbackQueryHandler(button_handler))
app.add_handler(MessageHandler(filters.Document.ALL | filters.PHOTO | filters.TEXT & (~filters.COMMAND), handle_dekont))
app.add_handler(CommandHandler("cevap", admin_reply))
app.add_handler(CommandHandler("gecmis", gecmis))
app.add_handler(CommandHandler("feedback", feedback))
app.add_handler(CommandHandler("panel", panel))
app.add_handler(CommandHandler("dil", dil))
app.add_handler(CommandHandler("onayla", onayla))
app.add_handler(MessageHandler(filters.ALL, track_user), group=1)
app.add_handler(CommandHandler("duyuru", duyuru ))
app.add_handler(CommandHandler("adminpanel", adminpanel))

# Admin için /yanit <kullanıcı_id> <mesaj> komutu
async def yanitla(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id != ADMIN_ID:
        await update.message.reply_text("Bu komutu sadece admin kullanabilir.")
        return
    if len(context.args) < 2:
        await update.message.reply_text("Kullanım: /yanit <kullanıcı_id> <mesaj>")
        return
    try:
        user_id = int(context.args[0])
        mesaj = " ".join(context.args[1:])
        await context.bot.send_message(
            chat_id=user_id,
            text=f"💬 *Admin'den Yanıt:*\n\n{mesaj}",
            parse_mode="Markdown"
        )
        await update.message.reply_text("Yanıt kullanıcıya iletildi.")
    except Exception as e:
        await update.message.reply_text("Yanıt gönderilemedi. Komut: /yanit <kullanıcı_id> <mesaj>")

app.add_handler(CommandHandler("yanit", yanitla))

# Admin'in destek mesajlarına yanıt verebilmesi için reply handler
async def admin_support_reply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id != ADMIN_ID:
        return
    if update.message.reply_to_message and update.message.reply_to_message.message_id in SUPPORT_MAP:
        user_id = SUPPORT_MAP[update.message.reply_to_message.message_id]
        await context.bot.send_message(
            chat_id=user_id,
            text=f"💬 *Admin'den Yanıt:*\n\n{update.message.text}",
            parse_mode="Markdown"
        )
        await update.message.reply_text("Yanıt kullanıcıya iletildi.")

# Admin için /yanit <kullanıcı_id> <mesaj> komutu
async def yanitla(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id != ADMIN_ID:
        await update.message.reply_text("Bu komutu sadece admin kullanabilir.")
        return
    if len(context.args) < 2:
        await update.message.reply_text("Kullanım: /yanit <kullanıcı_id> <mesaj>")
        return
    try:
        user_id = int(context.args[0])
        mesaj = " ".join(context.args[1:])
        await context.bot.send_message(
            chat_id=user_id,
            text=f"💬 *Admin'den Yanıt:*\n\n{mesaj}",
            parse_mode="Markdown"
        )
        await update.message.reply_text("Yanıt kullanıcıya iletildi.")
    except Exception as e:
        await update.message.reply_text("Yanıt gönderilemedi. Komut: /yanit <kullanıcı_id> <mesaj>")

app.add_handler(MessageHandler(filters.REPLY & filters.TEXT, admin_support_reply))

app.run_polling()