import discord
import os
import requests
import random
import urllib.parse
from flask import Flask
from threading import Thread
from discord.ext import commands

DISCORD_TOKEN = os.getenv("DISCORD_TOKEN")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# ---------- RENDER PORT SERVER ----------
app = Flask(__name__)
@app.route('/')
def home():
    return "BaDBoYs-BoT Online Hai! 🔥"
def run_flask():
    port = int(os.getenv("PORT", 10000))
    app.run(host="0.0.0.0", port=port)
Thread(target=run_flask).start()
# ----------------------------------------

intents = discord.Intents.default()
intents.message_content = True
intents.members = True
intents.guilds = True
bot = commands.Bot(command_prefix="!", intents=intents, help_command=None)

TRUTH = [
    "Tera crush kaun hai? Naam bata 😏",
    "Kabhi kisi ki chat chupke se padhi hai?",
    "Sabse embarrassing moment kya tha tera?",
    "Kabhi jhooth bol ke pakde gaye ho?",
    "Kis teacher ko sabse zyada nafrat karte ho?",
    "Phone me sabse ajeeb search kya kiya hai?",
]
DARE = [
    "Apni DP 1 din ke liye kisi aur ki photo laga",
    "Apne crush ko 'Hi' bhej ke screenshot bhej",
    "10 baar bol - Main sabse bada chomu hu",
    "Apni gallery ki last photo bhej",
    "Kisi random bande ko 'I love you' bhej",
    "Apna naam badal ke 'BaDBoYs ka Chamcha' rakh 1 din ke liye",
]
QUOTES = [
    "BaDBoYs kabhi haar nahi maante 🔥",
    "Jitne wale alag nahi hote, wo bas haar nahi maante 😎",
    "Darr ke aage jeet hai, aur jeet ke aage BaDBoYs hai 🔥",
    "Apni kismat khud likhte hai BaDBoYs 💪",
    "Log kehte hai ruk ja, BaDBoYs kehte hai ud ja 🚀",
]
BALL = ["Haan bilkul 😎", "Nahi bhai, sapna dekhna band kar 😂", "Pakka hoga 🔥", "Mushkil hai bhai", "100% Haan", "Bhai tu rehne de", "Haan, lekin thoda wait kar", "Bilkul nahi 😂"]

# ---------- GEMINI AI ----------
def ask_gemini(user_msg):
    try:
        url = "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent"
        headers = {"x-goog-api-key": GEMINI_API_KEY, "Content-Type": "application/json"}
        prompt = "Tu BaDBoYs-BoT hai, funny Hinglish roaster hai. User ne bola: " + user_msg + " Iska short funny Hinglish me jawab de."
        payload = {"contents": [{"parts": [{"text": prompt}]}]}
        res = requests.post(url, headers=headers, json=payload, timeout=20)
        data = res.json()
        if "candidates" in data:
            return data["candidates"][0]["content"]["parts"][0]["text"]
        print("Gemini Error:", data)
    except Exception as e:
        print("Gemini Exception:", e)
    try:
        url2 = "https://text.pollinations.ai/" + urllib.parse.quote("Tu funny Hinglish roaster hai. User: " + user_msg)
        res2 = requests.get(url2, timeout=20)
        if res2.status_code == 200 and len(res2.text) > 5:
            return res2.text
    except:
        pass
    return "Abe thoda ruk ja, AI soch raha hai, fir se tag kar 😂"

# ---------- EVENTS ----------
@bot.event
async def on_ready():
    print("Bot Online: " + str(bot.user))
    await bot.change_presence(activity=discord.Game(name="BaDBoYs Mode ON 🔥 | !help"))

@bot.event
async def on_member_join(member):
    try:
        ch = discord.utils.get(member.guild.text_channels, name="general")
        if ch:
            await ch.send(f"Welcome {member.mention} 🔥 BaDBoYs ke server me aa gaya! `!help` likh ke dekh")
    except:
        pass

@bot.event
async def on_message(message):
    if message.author == bot.user:
        return
    msg = message.content.lower()
    if bot.user in message.mentions or "badboys" in msg:
        if not msg.startswith("!"):
            reply = ask_gemini(message.content)
            await message.reply(reply)
            return
    await bot.process_commands(message)

# ---------- BASIC ----------
@bot.command()
async def help(ctx):
    embed = discord.Embed(title="BaDBoYs-BoT 🔥 - Sab Commands", color=0xff0000)
    embed.add_field(name="🤖 AI Chat", value="`@BaDBoYs-BoT + msg`", inline=False)
    embed.add_field(name="😂 Fun", value="`!roast @user` `!joke` `!meme` `!quote` `!8ball <sawal>`", inline=False)
    embed.add_field(name="🎲 Game", value="`!truth` `!dare` `!coin` `!dice` `!rps <rock/paper/scissor>`", inline=False)
    embed.add_field(name="ℹ️ Info", value="`!avatar @user` `!userinfo @user` `!serverinfo` `!ping`", inline=False)
    embed.add_field(name="🛡️ Mod", value="`!clear <number>` `!kick @user` `!ban @user`", inline=False)
    embed.add_field(name="👑 Special", value="`!badboys` `!owner` `!say <msg>`", inline=False)
    embed.set_footer(text="Made by Adhyayan | BaDBoYs Forever 🔥")
    await ctx.send(embed=embed)

@bot.command()
async def badboys(ctx):
    await ctx.send("BaDBoYs-BoT AA GAYA! 🔥 Sabse khatarnak, sabse funny, Adhyayan ka bot 😎")

@bot.command()
async def owner(ctx):
    await ctx.send("Mera Malik **Adhyayan** hai 👑 BaDBoYs ka King 🔥")

@bot.command()
async def ping(ctx):
    await ctx.send(f"Pong! 🏓 {round(bot.latency * 1000)}ms - Full speed me hu bhai 🔥")

@bot.command()
async def say(ctx, *, text=None):
    if not text:
        await ctx.send("Kya bolu bhai? `!say kuch bhi` likh")
        return
    await ctx.send(text)

# ---------- FUN - AB SAB AI SE, KABHI REPEAT NAHI HOGA ----------
@bot.command()
async def roast(ctx, member: discord.Member = None):
    target = member.mention if member else "is bande"
    reply = ask_gemini(f"{target} ko funny tareeke se roast kar. Ekdam naya roast bana, jo pehle kabhi nahi bola ho. Short me, Hinglish me.")
    await ctx.send(reply)

@bot.command()
async def joke(ctx):
    reply = ask_gemini("Ek ekdam naya funny Hinglish joke suna, jo pehle kabhi nahi sunaya ho. Short me.")
    await ctx.send(reply)

@bot.command()
async def quote(ctx):
    reply = ask_gemini("Ek naya BaDBoYs style motivational quote bana, Hinglish me, short me.")
    await ctx.send(reply)

@bot.command()
async def meme(ctx):
    try:
        r = requests.get("https://meme-api.com/gimme", timeout=10).json()
        embed = discord.Embed(title=r.get("title", "Meme 😂"), color=0x00ff00)
        embed.set_image(url=r.get("url"))
        await ctx.send(embed=embed)
    except:
        await ctx.send("Meme load nahi hua, net slow hai bhai 😂")

@bot.command(name="8ball")
async def eightball(ctx, *, question=None):
    if not question:
        await ctx.send("Sawal to puch bhai! `!8ball kya me pass hounga?`")
        return
    await ctx.send(f"🎱 Sawal: {question}\nJawab: {random.choice(BALL)}")

@bot.command()
async def truth(ctx):
    reply = ask_gemini("Ek naya funny Truth question bana Truth or Dare game ke liye, Hinglish me, short me.")
    await ctx.send("**Truth 😏:** " + reply)

@bot.command()
async def dare(ctx):
    reply = ask_gemini("Ek naya funny Dare bana Truth or Dare game ke liye, Hinglish me, short me, safe wala.")
    await ctx.send("**Dare 🔥:** " + reply)

@bot.command()
async def coin(ctx):
    await ctx.send("🪙 " + random.choice(["Heads! 😎", "Tails! 🔥"]))

@bot.command()
async def dice(ctx):
    await ctx.send(f"🎲 Dice: {random.randint(1, 6)}")

@bot.command()
async def rps(ctx, choice=None):
    if not choice:
        await ctx.send("`!rps rock` ya `!rps paper` ya `!rps scissor` likh")
        return
    bot_choice = random.choice(["rock", "paper", "scissor"])
    user = choice.lower()
    if user not in ["rock", "paper", "scissor"]:
        await ctx.send("Bhai rock/paper/scissor me se ek likh 😂")
        return
    if user == bot_choice:
        await ctx.send(f"Maine bhi {bot_choice} chuna - Draw! 😂")
    elif (user == "rock" and bot_choice == "scissor") or (user == "paper" and bot_choice == "rock") or (user == "scissor" and bot_choice == "paper"):
        await ctx.send(f"Maine {bot_choice} chuna - Tu jeet gaya 🔥")
    else:
        await ctx.send(f"Maine {bot_choice} chuna - Tu haar gaya 😂 BaDBoYs jeet gaya!")

# ---------- INFO ----------
@bot.command()
async def avatar(ctx, member: discord.Member = None):
    member = member or ctx.author
    embed = discord.Embed(title=f"{member.name} ka Avatar", color=0x00ffff)
    embed.set_image(url=member.display_avatar.url)
    await ctx.send(embed=embed)

@bot.command()
async def userinfo(ctx, member: discord.Member = None):
    member = member or ctx.author
    embed = discord.Embed(title=f"{member.name} ki Info", color=0xff00ff)
    embed.add_field(name="Name", value=member.name, inline=True)
    embed.add_field(name="ID", value=str(member.id), inline=True)
    embed.add_field(name="Joined", value=str(member.joined_at.date()) if member.joined_at else "Pata nahi", inline=False)
    embed.set_thumbnail(url=member.display_avatar.url)
    await ctx.send(embed=embed)

@bot.command()
async def serverinfo(ctx):
    g = ctx.guild
    embed = discord.Embed(title=f"{g.name} 🔥", color=0xffff00)
    embed.add_field(name="Members", value=str(g.member_count), inline=True)
    embed.add_field(name="Owner", value=str(g.owner), inline=True)
    embed.add_field(name="Channels", value=str(len(g.channels)), inline=True)
    await ctx.send(embed=embed)

# ---------- MOD ----------
@bot.command()
@commands.has_permissions(manage_messages=True)
async def clear(ctx, amount: int = 5):
    await ctx.channel.purge(limit=amount + 1)
    await ctx.send(f"{amount} msg uda diye 🔥", delete_after=3)

@bot.command()
@commands.has_permissions(kick_members=True)
async def kick(ctx, member: discord.Member, *, reason="BaDBoYs ne bola"):
    await member.kick(reason=reason)
    await ctx.send(f"{member.mention} ko kick kar diya 😎")

@bot.command()
@commands.has_permissions(ban_members=True)
async def ban(ctx, member: discord.Member, *, reason="BaDBoYs ne bola"):
    await member.ban(reason=reason)
    await ctx.send(f"{member.mention} ko ban kar diya 🔥")

bot.run(DISCORD_TOKEN)
