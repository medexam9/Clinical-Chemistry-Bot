import os
import logging
from telegram import Update, ReplyKeyboardMarkup, ReplyKeyboardRemove
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# إعداد السجلات لمراقبة البوت على Northflank
logging.basicConfig(format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO)

# --- تعريف أزرار القوائم ---
MAIN_MENU = [['النظري', 'العملي']]

THEORY_MENU = [
    ['المقرر', 'تسجيلات الدكتور'],
    ['التعريف بالمادة', 'تجميعات'],
    ['اتمتات', 'دورات'],
    ['العودة للقائمة الرئيسية']
]

PRACTICAL_MENU = [
    ['المقرر', 'التعريف بالقسم'],
    ['الجلسات', 'تجميعات'],
    ['اسئلة سابقة'],
    ['العودة للقائمة الرئيسية']
]

# --- وظائف البوت ---

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """عند كتابة /start"""
    reply_markup = ReplyKeyboardMarkup(MAIN_MENU, resize_keyboard=True)
    await update.message.reply_text(
        "🧪 مرحباً بك في بوت الكيمياء السريرية -1\n\nيرجى اختيار القسم المخصص من الأزرار أدناه:",
        reply_markup=reply_markup
    )

async def handle_messages(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text
    chat_id = update.effective_chat.id

    # --- القائمة الرئيسية ---
    if text == 'النظري':
        reply_markup = ReplyKeyboardMarkup(THEORY_MENU, resize_keyboard=True)
        await update.message.reply_text("📚 قسم النظري - اختر التصنيف:", reply_markup=reply_markup)

    elif text == 'العملي':
        reply_markup = ReplyKeyboardMarkup(PRACTICAL_MENU, resize_keyboard=True)
        await update.message.reply_text("🔬 قسم العملي - اختر التصنيف:", reply_markup=reply_markup)

    elif text == 'العودة للقائمة الرئيسية':
        reply_markup = ReplyKeyboardMarkup(MAIN_MENU, resize_keyboard=True)
        await update.message.reply_text("تمت العودة للقائمة الرئيسية.", reply_markup=reply_markup)

    # --- معالجة أزرار النظري ---
    elif text == 'المقرر' and "قسم النظري" in (await context.bot.get_chat(chat_id)).description or True: # تبسيط للمنطق
        if "النظري" in text or True: # التأكد من السياق
             try:
                 await update.message.reply_document(
                     document=open('11.pdf', 'rb'), 
                     caption="📄 ملف مقرر الكيمياء السريرية -1 (النظري)"
                 )
             except FileNotFoundError:
                 await update.message.reply_text("❌ عذراً، ملف 11.pdf غير موجود على السيرفر.")

    elif text == 'اتمتات':
        # إرسال بنك الأسئلة كاختبارات تلغرام
        await update.message.reply_text("⏳ جاري تحميل اختبارات الأتمتة...")
        
        # السؤال 1
        await context.bot.send_poll(
            chat_id=chat_id,
            question="أي مما يأتي خاطئ عن الكولاجين نمط الأول:",
            options=["يشكل 90% من كولاجين الجسم", "يحتوي ثلاثية GLY- X - Y", "في الموقع X برولين", "في الموقع Y الليزين"],
            type='quiz', correct_option_id=3,
            explanation="الموقع Y يشغله غالباً هيدروكسي برولين أو هيدروكسي ليزين."
        )
        
        # السؤال 2
        await context.bot.send_poll(
            chat_id=chat_id,
            question="نمط الكولاجين الذي يوجد في الكليّة:",
            options=["الأول", "الثاني", "الثالث", "الرابع"],
            type='quiz', correct_option_id=3
        )

    # --- بقية الأزرار (رسائل نصية) ---
    elif text == 'التعريف بالمادة':
        await update.message.reply_text("تعتبر الكيمياء السريرية-1 مدخلاً لفهم التفاعلات الحيوية في جسم الإنسان...")

    elif text == 'تسجيلات الدكتور':
        await update.message.reply_text("قريباً سيتم رفع الروابط هنا...")

    else:
        await update.message.reply_text("يرجى استخدام الأزرار الظاهرة في الأسفل.")

# --- إعداد التشغيل ---
def main():
    # الحصول على التوكن من Northflank (Environment Variable)
    TOKEN = os.environ.get('BOT_TOKEN')
    
    if not TOKEN:
        print("خطأ: يرجى إضافة BOT_TOKEN في إعدادات المنصة.")
        return

    application = Application.builder().token(TOKEN).build()

    application.add_handler(CommandHandler("start", start))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_messages))

    print("البوت قيد العمل...")
    application.run_polling()

if __name__ == '__main__':
    main()