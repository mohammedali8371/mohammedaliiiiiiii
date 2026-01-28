import json
from pyrogram import Client, filters
from pyrogram.types import InlineKeyboardMarkup, InlineKeyboardButton

# ⚠️ توكن البوت
BOT_TOKEN = "8005207043:AAEklfY6ObQl-ENA3OEtrsdFTyi2QPzyGEs"

# إنشاء البوت (متوافق مع Pyrogram 2.x)
app = Client("ZakhrafaBot", bot_token=BOT_TOKEN)

# القناة الخاصة بالمطور
DEV_CHANNEL = "https://t.me/lmh716"
# ايدي الادمن
ADMIN_ID = 7958260008

# تحميل الزخارف
with open("decorations.json", "r", encoding="utf-8") as f:
    decorations_data = json.load(f)

# حفظ حالة المستخدم
user_state = {}

# أزرار التنقل
def navigation_buttons(user_id):
    return InlineKeyboardMarkup([
        [
            InlineKeyboardButton("⬅️", callback_data=f"prev|{user_id}"),
            InlineKeyboardButton("➡️", callback_data=f"next|{user_id}")
        ]
    ])

# أزرار اختيار نوع الزخرفة
def type_buttons(word):
    types = decorations_data.get(word, {}).keys()
    buttons = []
    for t in types:
        buttons.append([InlineKeyboardButton(t, callback_data=f"type|{t}|{word}")])
    return InlineKeyboardMarkup(buttons)

# استقبال النصوص من المستخدم
@app.on_message(filters.text)
def handle_text(client, message):
    word = message.text.strip()
    user_id = message.from_user.id

    if word not in decorations_data:
        message.reply_text(f"❌ لا توجد زخارف لهذه الكلمة. حاول كلمة أخرى.\n🔹 قناة المطور: {DEV_CHANNEL}")
        return
    
    # عرض أزرار اختيار نوع الزخرفة
    message.reply_text(f"اختر نوع الزخرفة للكلمة: {word}", reply_markup=type_buttons(word))

# التعامل مع أزرار اختيار النوع والتنقل
@app.on_callback_query()
def handle_buttons(client, query):
    data = query.data
    user_id = query.from_user.id

    if data.startswith("type"):
        _, ztype, word = data.split("|")
        decor_list = decorations_data[word][ztype]
        user_state[user_id] = {"decor_list": decor_list, "index": 0}
        query.message.reply_text(decor_list[0], reply_markup=navigation_buttons(user_id))
        query.answer()
        return
    
    if data.startswith("next") or data.startswith("prev"):
        if user_id not in user_state:
            query.answer("❌ حدث خطأ، أعد اختيار نوع الزخرفة.")
            return
        state = user_state[user_id]
        index = state["index"]
        decor_list = state["decor_list"]

        if data.startswith("next"):
            index += 1
            if index >= len(decor_list):
                index = 0
        else:
            index -= 1
            if index < 0:
                index = len(decor_list) - 1
        
        state["index"] = index
        query.message.edit_text(decor_list[index], reply_markup=navigation_buttons(user_id))
        query.answer()

# تشغيل البوت
print("بوت الزخرفة المتطور جدًا جدًا شغال الآن...")
app.run()
