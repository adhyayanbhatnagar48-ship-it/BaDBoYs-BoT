import discord
from discord.ext import commands
import os
import random
import requests
import urllib.parse
from flask import Flask
from threading import Thread

app = Flask('')
@app.route('/')
def home():
    return "BaDBoYs-BoT is Live!"

def run():
    port = int(os.environ.get("PORT", 8080))
    app.run(host="0.0.0.0", port=port)
Thread(target=run, daemon=True).start()

intents = discord.Intents.default()
intents.message_content = True
intents.members = True
bot = commands.Bot(command_prefix="!", intents=intents)

def ask_gemini(user_msg):
    try:
        prompt = "Tu BaDBoYs-BoT hai, funny Hinglish roaster hai. User ne bola: " + user_msg + " Iska short funny Hinglish me jawab de."
        url = "https://text.pollinations.ai/" + urllib.parse.quote(prompt)
        res = requests.get(url, timeout=20)
        if res.status_code == 200 and len(res.text) > 5:
            return res.text
    except:
        pass
    roasts = [
        "Abe tu hi bolne aaya hai? Teri typing dekh ke keyboard bhi ro raha hai 😂",
        "Bhai tu itna slow hai, Google bhi tujhe search karne se mana kar de 😭",
        "Tu hi bol raha hai? Teri shakal dekh ke WiFi bhi disconnect ho gaya",
        "Abe jaa na, tu roast karne layak bhi nahi, tu to trailer hai",
        "Teri aukat dekh ke mera code bhi error de raha hai bhai 😂"
    ]
    return random.choice(roasts)

@bot.event
async def on_ready():
    print(f"Logged in as {bot.user}")
    await bot.change_presence(activity=discord.Game(name="!help | BaDBoYs-BoT"))

@bot.event
async def on_message(message):
    if message.author.bot:
        return
    if bot.user in message.mentions:
        msg = message.content.replace(f"<@{bot.user.id}>", "").strip()
        if not msg:
            msg = "hi"
        reply = ask_gemini(msg)
        await message.channel.send(reply)
        return
    await bot.process_commands(message)

@bot.command()
async def help(ctx):
    await ctx.send("**BaDBoYs-BoT Commands:**\n!help - Ye list\n!roast @user - Roast\n!joke - Joke\n!meme - Meme\n!truth - Truth\n!dare - Dare\n!clear 10 - Msg delete\n!kick @user - Kick\n!ban @user - Ban\nAur mujhe tag karke kuch bhi puchh sakte ho!")

@bot.command()
async def roast(ctx, member: discord.Member = None):
    if not member:
        await ctx.send("Kisko roast karu? Kisi ko tag to kar!")
        return
    await ctx.send(ask_gemini(f"{member.name} ko roast karo"))

@bot.command()
async def joke(ctx):
    await ctx.send(ask_gemini("Ek funny Hinglish joke sunao"))

@bot.command()
async def meme(ctx):
    await ctx.send("https://i.imgflip.com/" + random.choice(["1bij.jpg","30b1gx.jpg","9ehk.jpg"]) )

@bot.command()
async def truth(ctx):
    await ctx.send(ask_gemini("Ek funny truth dare question de"))

@bot.command()
async def dare(ctx):
    await ctx.send(ask_gemini("Ek funny dare de"))

@bot.command()
@commands.has_permissions(manage_messages=True)
async def clear(ctx, amount: int = 5):
    await ctx.channel.purge(limit=amount+1)
    await ctx.send(f"{amount} msg uda diye! 🧹", delete_after=3)

@bot.command()
@commands.has_permissions(kick_members=True)
async def kick(ctx, member: discord.Member):
    await member.kick()
    await ctx.send(f"{member.name} ko kick kar diya! 👋")

@bot.command()
@commands.has_permissions(ban_members=True)
async def ban(ctx, member: discord.Member):
    await member.ban()
    await ctx.send(f"{member.name} ko ban kar diya! 🔨")

bot.run(os.getenv("DISCORD_TOKEN"))
