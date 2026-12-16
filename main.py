import threading, os
from http.server import HTTPServer, BaseHTTPRequestHandler
class H(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200); self.end_headers(); self.wfile.write(b"Bot is alive!")
    def log_message(self, *a): pass
threading.Thread(target=lambda: HTTPServer(('0.0.0.0', int(os.environ.get('PORT', 10000))), H).serve_forever(), daemon=True).start()
import discord
import os
import requests

intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = discord.Client(intents=intents)

GEMINI_API_KEY = os.getenv("GEMINI_API__KEY")
DISCORD_TOKEN = os.getenv("DISCORD_TOKEN")

def get_xavier_reply(user_text, username):
    prompt = f"""Tu Xavier hai, ek savage Hinglish roaster jo Discord server me rehta hai.
    Tera naam BadBoysPvPer hai.
    User {username} ne tujhe tag karke bola: {user_text}
    Ab isko 4-5 line me funny, savage tarike se roast kar, jaise dost roast karte hai.
    Hindi + English mix me bol. Emoji use kar.
    Gaali mat de, bas funny beizzati kar. Har baar naya roast de."""

    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent?key={GEMINI_API_KEY}"
    data = {"contents": [{"parts": [{"text": prompt}]}]}
    try:
        res = requests.post(url, json=data, timeout=20).json()
        return res.json()['candidates'][0]['content']['parts'][0]['text']
    except Exception as e:
        print(e)
        return "Bhai mera dimag hang ho gaya, fir se tag kar 😂"

@bot.event
async def on_ready():
    print(f"ONLINE HO GAYA {bot.user}")

@bot.event
async def on_message(message):
    if message.author.bot:
        return
    if bot.user in message.mentions:
        user_text = message.content.replace(f"<@{bot.user.id}>", "").replace(f"<@!{bot.user.id}>", "").strip()
        if not user_text:
            user_text = "Yo bol"
        async with message.channel.typing():
            reply = get_xavier_reply(user_text, message.author.name)
        await message.reply(reply)

bot.run(DISCORD_TOKEN)
