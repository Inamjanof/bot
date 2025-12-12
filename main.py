import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, CallbackQueryHandler, ContextTypes, filters

# Logging sozlamalari
logging.basicConfig(format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO)
logger = logging.getLogger(__name__)

# SIZNING TELEGRAM ID'INGIZ (ustoz)
USTOZ_ID = 1310152561  # Bu yerga o'z telegram ID'ingizni qo'ying

# Bot tokeni
BOT_TOKEN = "8561165561:AAEd17EHGxiSJeuapSA8GqcKWEtYT5aD3q8"  # Bu yerga BotFather'dan olgan tokenni qo'ying

# /start komandasi
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    await update.message.reply_text(
        f"Assalomu alaykum {user.first_name}!\n\n"
        "Men ustoz bilan bog'lanish botimanm. Sizga qanday yordam bera olaman:\n\n"
        "📝 Xabar yozishingiz mumkin\n"
        "📎 Fayl yuborishingiz mumkin\n"
        "🖼 Rasm yuborishingiz mumkin\n\n"
        "Xabaringizni yuboring, ustoz tez orada javob beradi!"
    )

# Matn xabarlarni qabul qilish
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    user_message = update.message.text
    
    # O'quvchiga tasdiq
    await update.message.reply_text("✅ Xabaringiz ustozga yuborildi. Tez orada javob olasiz!")
    
    # Ustozga xabar yuborish
    keyboard = [
        [InlineKeyboardButton("💬 Javob berish", callback_data=f"reply_{user.id}")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await context.bot.send_message(
        chat_id=USTOZ_ID,
        text=f"📩 Yangi xabar:\n\n"
             f"👤 Ism: {user.first_name} {user.last_name or ''}\n"
             f"🆔 Username: @{user.username or 'Yo\'q'}\n"
             f"🔢 ID: {user.id}\n\n"
             f"📝 Xabar:\n{user_message}",
        reply_markup=reply_markup
    )

# Rasm qabul qilish
async def handle_photo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    photo = update.message.photo[-1]
    caption = update.message.caption or "Izoh yo'q"
    
    # O'quvchiga tasdiq
    await update.message.reply_text("✅ Rasmingiz ustozga yuborildi!")
    
    # Ustozga rasm yuborish
    keyboard = [
        [InlineKeyboardButton("💬 Javob berish", callback_data=f"reply_{user.id}")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await context.bot.send_photo(
        chat_id=USTOZ_ID,
        photo=photo.file_id,
        caption=f"🖼 Yangi rasm:\n\n"
                f"👤 Ism: {user.first_name} {user.last_name or ''}\n"
                f"🆔 Username: @{user.username or 'Yo\'q'}\n"
                f"🔢 ID: {user.id}\n\n"
                f"📝 Izoh: {caption}",
        reply_markup=reply_markup
    )

# Fayl qabul qilish
async def handle_document(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    document = update.message.document
    caption = update.message.caption or "Izoh yo'q"
    
    # O'quvchiga tasdiq
    await update.message.reply_text("✅ Faylingiz ustozga yuborildi!")
    
    # Ustozga fayl yuborish
    keyboard = [
        [InlineKeyboardButton("💬 Javob berish", callback_data=f"reply_{user.id}")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await context.bot.send_document(
        chat_id=USTOZ_ID,
        document=document.file_id,
        caption=f"📎 Yangi fayl:\n\n"
                f"👤 Ism: {user.first_name} {user.last_name or ''}\n"
                f"🆔 Username: @{user.username or 'Yo\'q'}\n"
                f"🔢 ID: {user.id}\n\n"
                f"📄 Fayl: {document.file_name}\n"
                f"📝 Izoh: {caption}",
        reply_markup=reply_markup
    )

# Video qabul qilish
async def handle_video(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    video = update.message.video
    caption = update.message.caption or "Izoh yo'q"
    
    await update.message.reply_text("✅ Videongiz ustozga yuborildi!")
    
    keyboard = [
        [InlineKeyboardButton("💬 Javob berish", callback_data=f"reply_{user.id}")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await context.bot.send_video(
        chat_id=USTOZ_ID,
        video=video.file_id,
        caption=f"🎥 Yangi video:\n\n"
                f"👤 Ism: {user.first_name} {user.last_name or ''}\n"
                f"🆔 Username: @{user.username or 'Yo\'q'}\n"
                f"🔢 ID: {user.id}\n\n"
                f"📝 Izoh: {caption}",
        reply_markup=reply_markup
    )

# Callback (javob berish tugmasi)
async def button_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    
    # User ID ni ajratib olish
    user_id = int(query.data.split('_')[1])
    
    # Javob berish rejimiga o'tkazish
    context.user_data['replying_to'] = user_id
    
    await query.edit_message_reply_markup(reply_markup=None)
    await query.message.reply_text(
        f"✍️ Endi yuboradigan xabaringiz foydalanuvchiga (ID: {user_id}) yuboriladi.\n\n"
        "Xabar, rasm yoki fayl yuboring. Bekor qilish uchun /cancel yozing."
    )

# Ustoz javobini yuborish
async def send_reply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id != USTOZ_ID:
        return
    
    if 'replying_to' not in context.user_data:
        return
    
    target_user_id = context.user_data['replying_to']
    
    try:
        # Turli xil xabar turlarini yuborish
        if update.message.text:
            await context.bot.send_message(
                chat_id=target_user_id,
                text=f"📬 Ustoz javob:\n\n{update.message.text}"
            )
        elif update.message.photo:
            await context.bot.send_photo(
                chat_id=target_user_id,
                photo=update.message.photo[-1].file_id,
                caption=f"📬 Ustoz javob:\n\n{update.message.caption or ''}"
            )
        elif update.message.document:
            await context.bot.send_document(
                chat_id=target_user_id,
                document=update.message.document.file_id,
                caption=f"📬 Ustoz javob:\n\n{update.message.caption or ''}"
            )
        elif update.message.video:
            await context.bot.send_video(
                chat_id=target_user_id,
                video=update.message.video.file_id,
                caption=f"📬 Ustoz javob:\n\n{update.message.caption or ''}"
            )
        
        await update.message.reply_text("✅ Javob yuborildi!")
        del context.user_data['replying_to']
        
    except Exception as e:
        await update.message.reply_text(f"❌ Xatolik: {str(e)}")

# Javob berishni bekor qilish
async def cancel_reply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if 'replying_to' in context.user_data:
        del context.user_data['replying_to']
        await update.message.reply_text("❌ Javob berish bekor qilindi.")
    else:
        await update.message.reply_text("Hozirda javob berish rejimida emassiz.")

def main():
    # Application yaratish
    app = Application.builder().token(BOT_TOKEN).build()
    
    # Handlerlar
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("cancel", cancel_reply))
    app.add_handler(CallbackQueryHandler(button_callback))
    
    # Ustoz javoblarini ushlash (replying_to mavjud bo'lsa)
    app.add_handler(MessageHandler(
        filters.TEXT & ~filters.COMMAND & filters.User(user_id=USTOZ_ID), 
        send_reply
    ))
    app.add_handler(MessageHandler(
        filters.PHOTO & filters.User(user_id=USTOZ_ID), 
        send_reply
    ))
    app.add_handler(MessageHandler(
        filters.Document.ALL & filters.User(user_id=USTOZ_ID), 
        send_reply
    ))
    app.add_handler(MessageHandler(
        filters.VIDEO & filters.User(user_id=USTOZ_ID), 
        send_reply
    ))
    
    # O'quvchilardan kelgan xabarlar
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    app.add_handler(MessageHandler(filters.PHOTO, handle_photo))
    app.add_handler(MessageHandler(filters.Document.ALL, handle_document))
    app.add_handler(MessageHandler(filters.VIDEO, handle_video))
    
    # Botni ishga tushirish
    print("Bot ishga tushdi...")
    print(f"Ustoz ID: {USTOZ_ID}")
    app.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == '__main__':
    main()