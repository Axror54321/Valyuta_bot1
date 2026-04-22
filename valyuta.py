import requests
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

TOKEN = "8738642299:AAEq8rVN4nk1VjsXv36koaAlsRguu3Awg5c"

# Valyuta kursini olish
def get_currency():
    url = "https://api.exchangerate-api.com/v4/latest/USD"
    response = requests.get(url)
    data = response.json()
    return data["rates"]

# /start komandasi
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Salom! 💰\nValyuta kursini bilish uchun /kurs yozing"
    )

# /kurs komandasi
async def kurs(update: Update, context: ContextTypes.DEFAULT_TYPE):
    rates = get_currency()
    
    uzs = rates.get("UZS", "topilmadi")
    eur = rates.get("EUR", "topilmadi")
    rub = rates.get("RUB", "topilmadi")

    text = f"""
💱 Valyuta kurslari (USD asosida):

🇺🇿 UZS: {uzs}
🇪🇺 EUR: {eur}
🇷🇺 RUB: {rub}
"""
    await update.message.reply_text(text)

# Botni ishga tushirish
app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("kurs", kurs))

print("Bot ishlayapti...")
app.run_polling()
