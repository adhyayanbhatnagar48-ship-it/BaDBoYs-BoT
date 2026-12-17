import discord
import os
import requests
import random
import urllib.parse
from flask import Flask
from threading import Thread
from discord.ext import commands
DISCORD_TOKEN = os.getenv("DISCORD_TOKEN")
POLLI_KEY = os.getenv("POLLI_KEY")
app = Flask(__name__)
@app.route('/')
def home():
    return "BaDBoYs-BoT Online Hai! 🔥"
def run_flask():
    port = int(os.getenv("PORT", 10000))
    app.run(host="0.0.0.0", port=port)
Thread(target=run_flask).start()
intents = discord.Intents.default()
intents.message_content = True
intents.members = True
intents.guilds = True
bot = commands.Bot(command_prefix="!", intents=intents)

def ask_ai(user_msg):
    try:
        headers = {"Authorization": f"Bearer {POLLI_KEY}", "Content-Type": "application/json"}
        data = {"model": "openai/gpt-5.4-nano", "messages": [{"role": "system", "content": "Tu BaDBoYs-BoT hai, funny Hinglish me, short me jawab de."}, {"role": "user", "content": user_msg}], "max_tokens": 300}
        r = requests.post("https://gen.pollinations.ai/v1/chat/completions", headers=headers, json=data, timeout=60)
        print("POLLI STATUS:", r.status_code, r.text[:300])
        if r.status_code == 200:
            return r.json()["choices"][0]["message"]["content"].strip()
        # Fallback - simple GET wala
        url = f"https://gen.pollinations.ai/text/{urllib.parse.quote(user_msg)}?key={POLLI_KEY}&model=openai"
        r2 = requests.get(url, timeout=60)
        if r2.status_code == 200 and len(r2.text) > 0:
            return r2.text.strip()
    except Exception as e:
        print("AI ERROR:", e)
    return None

@bot.event
async def on_ready():
    print("Bot Online: " + str(bot.user))
    await bot.change_presence(activity=discord.Game(name="!help | BaDBoYs-BoT 🔥"))
@bot.event
async def on_message(message):
    if message.author == bot.user:
        return
    msg = message.content.lower()
    if bot.user in message.mentions or "badboys" in msg:
        if not msg.startswith("!"):
            reply = ask_ai(message.content) or "Fir try kar 😅"
            await message.reply(reply[:2000])
            return
    await bot.process_commands(message)
@bot.command()
async def ping(ctx):
    await ctx.send(f"Pong! 🏓 {round(bot.latency*1000)}ms")
@bot.command()
async def ai(ctx, *, question=None):
    if not question:
        await ctx.send("Sawal to puch bhai! `!ai hi`")
        return
    await ctx.send("Soch raha hu...")
    reply = ask_ai(question)
    if reply:
        await ctx.send(reply[:2000])
    else:
        await ctx.send("Fir try kar 😅 - Pollinations ka balance khatam ho sakta hai, enter.pollinations.ai pe check kar")
bot.run(DISCORD_TOKEN)
