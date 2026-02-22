import logging
import requests
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, ContextTypes, CommandHandler, CallbackQueryHandler

API_BASE = "http://127.0.0.1:8000/api/containers/"
logging.basicConfig(level=logging.INFO)

# Asosiy menyu tugmalari
def main_menu_keyboard():
    keyboard = [
        [InlineKeyboardButton("📊 Konteynerlar", callback_data='list'),
         InlineKeyboardButton("📈 Tizim holati", callback_data='stats')],
        [InlineKeyboardButton("🚀 Yangi qo'shish", callback_data='create'),
         InlineKeyboardButton("🔥 STRESS TEST", callback_data='stress')],
        [InlineKeyboardButton("🛑 Tozalash", callback_data='stop_all')]
    ]
    return InlineKeyboardMarkup(keyboard)

# Orqaga qaytish tugmasi
def back_button():
    return InlineKeyboardMarkup([[InlineKeyboardButton("⬅️ Orqaga", callback_data='main_menu')]])

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("🤖 **Sentinel Docker Control**\nBoshqaruv paneliga xush kelibsiz!", 
                                   reply_markup=main_menu_keyboard(), parse_mode='Markdown')

async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data == 'main_menu':
        await query.edit_message_text("🤖 **Sentinel Docker Control**\nTanlang:", reply_markup=main_menu_keyboard(), parse_mode='Markdown')

    elif query.data == 'list':
        res = requests.get(f"{API_BASE}list/").json()
        text = "📋 **Ishlayotganlar:**\n" + "\n".join([f"🔹 {c['name']}" for c in res]) if res else "📭 Bo'sh"
        await query.edit_message_text(text, reply_markup=back_button(), parse_mode='Markdown')

    elif query.data == 'stats':
        s = requests.get(f"{API_BASE}stats/").json()
        text = (f"🖥 **Intel Core Ultra 7 Holati:**\n\n"
                f"🔥 CPU Yuklamasi: `{s['cpu_usage']}%`\n"
                f"🧠 RAM Ishlatilishi: `{s['ram_usage']}%`\n"
                f"📦 Konteynerlar: `{s['container_count']} ta`\n")
        await query.edit_message_text(text, reply_markup=back_button(), parse_mode='Markdown')

    elif query.data == 'create':
        requests.post(f"{API_BASE}list/")
        await query.edit_message_text("✅ Konteyner yaratildi!", reply_markup=back_button())

    elif query.data == 'stress':
        requests.post(f"{API_BASE}stress/")
        await query.edit_message_text("🔥 Stress test boshlandi (30s)!", reply_markup=back_button())

    elif query.data == 'stop_all':
        requests.delete(f"{API_BASE}list/")
        await query.edit_message_text("🛑 Tozalandi!", reply_markup=back_button())

if __name__ == '__main__':
    TOKEN = "TOKEN BOT"
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler('start', start))
    app.add_handler(CallbackQueryHandler(button))
    app.run_polling()