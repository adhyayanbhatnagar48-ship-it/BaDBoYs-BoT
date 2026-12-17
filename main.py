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
print("TOKEN CHECK:", len(DISCORD_TOKEN) if DISCORD_TOKEN else "TOKEN NAHI MILA")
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
            try:
                prompt = f"Tu BaDBoYs-BoT hai, funny Hinglish me, short me jawab de. User: {message.content}"
                url = f"https://gen.pollinations.ai/{urllib.parse.quote(prompt)}?model=openai&key={POLLI_KEY}"
                res = requests.get(url, timeout=60)
                await message.reply(res.text.strip()[:2000] if res.status_code == 200 else "Fir try kar 😅")
            except:
                await message.reply("Fir try kar 😅")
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
    try:
        prompt = f"Tu BaDBoYs-BoT hai, funny Hinglish me, short me jawab de. User: {question}"
        url = f"https://gen.pollinations.ai/{urllib.parse.quote(prompt)}?model=openai&key={POLLI_KEY}"
        res = requests.get(url, timeout=60)
        await ctx.send(res.text.strip()[:2000] if res.status_code == 200 else "Fir try kar 😅")
    except:
        await ctx.send("Fir try kar 😅")
bot.run(DISCORD_TOKEN)
