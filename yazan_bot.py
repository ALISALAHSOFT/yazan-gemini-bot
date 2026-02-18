import telebot
import google.generativeai as genai
import os

# بيانات الاعتماد التي أرسلتها يا علي
GEMINI_KEY = "AIzaSyCTyeFEl1VhABOo9-IvEhsRkUFJ0g7cBik"
TELEGRAM_TOKEN = "8325498241:AAHXw01Iq2XfpnZvOOAzvK0OKCBr_s86PtI"

# إعداد نموذج Gemini (استخدمنا 2.0-flash لأنه الأسرع)
genai.configure(api_key=GEMINI_KEY)
model = genai.GenerativeModel('gemini-2.0-flash')

# إعداد بوت تليجرام
bot = telebot.TeleBot(TELEGRAM_TOKEN)

@bot.message_handler(func=lambda message: True)
def handle_message(message):
    try:
        # إرسال النص واستلام الرد
        response = model.generate_content(message.text)
        bot.reply_to(message, response.text)
    except Exception as e:
        # طباعة الخطأ في السيرفر للمتابعة
        print(f"حدث خطأ: {e}")

print("✅ البوت السحابي شغال الآن يا بشمهندس علي...")
bot.polling(none_stop=True)
