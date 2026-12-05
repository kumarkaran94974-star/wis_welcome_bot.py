import os
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup, WebAppInfo
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

BOT_TOKEN = os.environ.get("BOT_TOKEN", "9086837034:AAHnM4d-EXnByJ8IwJXLjV5PpnUqwmtbrYY")
WEB_APP_URL = os.environ.get("WEB_APP_URL", "https://wis-mini-game.netlify.app")
COMMUNITY_URL = os.environ.get("COMMUNITY_URL", "https://t.me/WISMiniGame")
X_URL = os.environ.get("X_URL", "https://x.com/WISMiniGame_0")
WELCOME_GIF_URL = os.environ.get(
    "WELCOME_GIF_URL",
    "https://media.giphy.com/media/v1.Y2lkPTc5MGI3NjExN2h5b2Z0eG91a2F5dGx6b2R0eG91a2F5dGx6b2R0eG91a2F5dCZlcD12MV9naWZzX3NlYXJjaCZjdD1n/3o6gDWzmAzrpi5DQU8/giphy.gif"
)

WELCOME_TEXT = (
    "🟡 Hello, WIS Miners!\n\n"
    "Welcome to the WIS Mini Game Center! 🎮✨ "
    "Complete fun and easy tasks like tapping coins or inviting friends "
    "to win rewards of ($WIS, SAT and so much more).\n\n"
    "🎉 Good luck, and let the fun begin!"
)


class HealthHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-type", "text/plain; charset=utf-8")
        self.end_headers()
        self.wfile.write(b"WIS Welcome Bot is running.")

    def log_message(self, format, *args):
        return


def start_health_server() -> None:
    port = int(os.environ.get("PORT", "10000"))
    server = HTTPServer(("0.0.0.0", port), HealthHandler)
    print(f"Health server listening on port {port}...", flush=True)
    server.serve_forever()


def build_keyboard() -> InlineKeyboardMarkup:
    keyboard = [
        [InlineKeyboardButton(text="🚀 Play for airdrop", web_app=WebAppInfo(url=WEB_APP_URL))],
        [InlineKeyboardButton(text="Join community", url=COMMUNITY_URL)],
        [InlineKeyboardButton(text="Follow X", url=X_URL)],
    ]
    return InlineKeyboardMarkup(keyboard)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    reply_markup = build_keyboard()
    if update.message:
        try:
            await update.message.reply_animation(
                animation=WELCOME_GIF_URL,
                caption=WELCOME_TEXT,
                reply_markup=reply_markup
            )
        except Exception:
            await update.message.reply_text(
                text=WELCOME_TEXT,
                reply_markup=reply_markup
            )


def main() -> None:
    threading.Thread(target=start_health_server, daemon=True).start()
    app = ApplicationBuilder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    print("Bot is running...", flush=True)
    app.run_polling()


if __name__ == "__main__":
    main()
  
