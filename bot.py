import telebot
import instaloader

bot = telebot.TeleBot("BU_YERGA_TOKEN_QO'Y")

loader = instaloader.Instaloader(save_metadata=False)

@bot.message_handler(commands=['start'])
def start(msg):
    bot.reply_to(msg, "Instagram link tashlang. Videoni yuklab beraman!")

@bot.message_handler(func=lambda m: "instagram.com" in m.text)
def download_inst(msg):
    link = msg.text
    bot.reply_to(msg, "⏳ Yuklanmoqda...")

    try:
        shortcode = link.split("/")[-2]
        post = instaloader.Post.from_shortcode(loader.context, shortcode)
        loader.download_post(post, target="download")

        video_path = f"download/{shortcode}.mp4"
        bot.send_video(msg.chat.id, open(video_path, "rb"))

    except:
        bot.reply_to(msg, "❌ Yuklab bo‘lmadi. Link xato bo‘lishi mumkin.")

bot.polling()