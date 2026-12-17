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
TRUTH = ["Tera crush kaun hai? Naam bata 😏","Kabhi kisi ki chat chupke se padhi hai?","Sabse embarrassing moment kya tha tera?","Kabhi jhooth bol ke pakde gaye ho?","Kis teacher ko sabse zyada nafrat karte ho?","Phone me sabse ajeeb search kya kiya hai?"]
DARE = ["Apni DP 1 din ke liye kisi aur ki photo laga de","Apne crush ko 'Hi' bhej ke screenshot bhej","10 baar bol - Main sabse bada chomu hu","Apni gallery ki last photo bhej","Kisi random bande ko 'I love you' bhej","Apna naam badal ke 'BaDBoYs ka Chamcha' rakh"]
QUOTES = ["BaDBoYs kabhi haar nahi maante 🔥","Jitne wale alag nahi hote, wo bas haar nahi maante","Darr ke aage jeet hai, aur jeet ke aage BaDBoYs 💪","Apni kismat khud likhte hai BaDBoYs 🔥","Log kehte hai ruk ja, BaDBoYs kehte hai bhag ja"]
BALL = ["Haan bilkul 😎","Nahi bhai, sapna dekh raha hai","Pakka 100%","Mushkil hai bhai","Bhai puch mat, haan hi samajh"]
def ask_pollinations(user_msg):
    try:
        prompt = f"Tu BaDBoYs-BoT hai, funny Hinglish me, short me jawab de. User: {user_msg}"
        url = f"https://gen.pollinations.ai/{urllib.parse.quote(prompt)}?model=openai&key={POLLI_KEY}"
        res = requests.get(url, timeout=60)
        if res.status_code == 200 and len(res.text) > 0:
            return res.text.strip()
    except Exception as e:
        print("Pollinations Exception:", e)
    return "Abe thoda ruk ja, AI soch raha hai, fir se try kar 😅"
@bot.event
async def on_ready():
    print("Bot Online: " + str(bot.user))
    await bot.change_presence(activity=discord.Game(name="!help | BaDBoYs-BoT 🔥"))
@bot.event
async def on_member_join(member):
    try:
        ch = discord.utils.get(member.guild.text_channels, name="general")
        if ch:
            await ch.send(f"Welcome {member.mention} 🔥 BaDBoYs me swagat hai!")
    except:
        pass
@bot.event
async def on_message(message):
    if message.author == bot.user:
        return
    msg = message.content.lower()
    if bot.user in message.mentions or "badboys" in msg:
        if not msg.startswith("!"):
            reply = ask_pollinations(message.content)
            await message.reply(reply)
            return
    await bot.process_commands(message)
@bot.command()
async def help(ctx):
    embed = discord.Embed(title="BaDBoYs-BoT 🔥")
    embed.add_field(name="🤖 AI Chat", value="`!ai <sawal>`, Bot ko tag karke pucho", inline=False)
    embed.add_field(name="😂 Fun", value="`!roast`, `!joke`, `!quote`, `!meme`, `!truth`, `!dare`", inline=False)
    embed.add_field(name="🎲 Game", value="`!coin`, `!dice`, `!rps`, `!8ball`", inline=False)
    embed.add_field(name="ℹ️ Info", value="`!avatar`, `!userinfo`, `!serverinfo`", inline=False)
    embed.add_field(name="🛡️ Mod", value="`!clear`, `!kick`, `!ban`", inline=False)
    embed.add_field(name="👑 Special", value="`!badboys`, `!owner`, `!ping`, `!say`", inline=False)
    embed.set_footer(text="Made by Adhyayan 🔥")
    await ctx.send(embed=embed)
@bot.command()
async def badboys(ctx):
    await ctx.send("BaDBoYs-BoT AA GAYA! 🔥")
@bot.command()
async def owner(ctx):
    await ctx.send("Mera Malik **Adhyayan** hai 👑")
@bot.command()
async def ping(ctx):
    await ctx.send(f"Pong! 🏓 {round(bot.latency*1000)}ms")
@bot.command()
async def say(ctx, *, text=None):
    if not text:
        await ctx.send("Kya bolu bhai? `!say hello` likh")
        return
    await ctx.send(text)
@bot.command()
async def ai(ctx, *, question=None):
    if not question:
        await ctx.send("Sawal to puch bhai! `!ai hi`")
        return
    await ctx.send(f"🤔 Sawal: {question}\nSoch raha hu...")
    reply = ask_pollinations(question)
    await ctx.send(reply[:2000])
@bot.command()
async def roast(ctx, member: discord.Member = None):
    target = member.mention if member else ctx.author.mention
    reply = ask_pollinations(f"{target} ko funny roast kar, halka wala, gaali mat de")
    await ctx.send(reply)
@bot.command()
async def joke(ctx):
    reply = ask_pollinations("Ek ekdam naya funny Hinglish joke suna, 2 line me")
    await ctx.send(reply)
@bot.command()
async def quote(ctx):
    reply = ask_pollinations("Ek naya BaDBoYs style motivational quote de Hinglish me")
    await ctx.send(reply)
@bot.command()
async def meme(ctx):
    try:
        r = requests.get("https://meme-api.com/gimme", timeout=10)
        data = r.json()
        embed = discord.Embed(title=data.get("title"))
        embed.set_image(url=data.get("url"))
        await ctx.send(embed=embed)
    except:
        await ctx.send("Meme load nahi hua, fir try kar")
@bot.command(name="8ball")
async def eightball(ctx, *, question=None):
    if not question:
        await ctx.send("Sawal to puch bhai! `!8ball kya me pass hounga?`")
        return
    await ctx.send(f"🎱 Sawal: {question}\nJawab: {random.choice(BALL)}")
@bot.command()
async def truth(ctx):
    reply = ask_pollinations("Ek naya funny Truth question de Hinglish me")
    await ctx.send("**Truth 😏:** " + reply)
@bot.command()
async def dare(ctx):
    reply = ask_pollinations("Ek naya funny Dare de Hinglish me, safe wala")
    await ctx.send("**Dare 🔥:** " + reply)
@bot.command()
async def coin(ctx):
    await ctx.send("🪙 " + random.choice(["Heads! Jeet gaya!", "Tails! Haar gaya!"]))
@bot.command()
async def dice(ctx):
    await ctx.send(f"🎲 Dice: {random.randint(1,6)}")
@bot.command()
async def rps(ctx, choice=None):
    if not choice:
        await ctx.send("`!rps rock` ya `!rps paper` ya `!rps scissors` likh")
        return
    bot_choice = random.choice(["rock", "paper", "scissors"])
    user = choice.lower()
    if user not in ["rock", "paper", "scissors"]:
        await ctx.send("Bhai rock/paper/scissors me se ek likh")
        return
    if user == bot_choice:
        await ctx.send(f"Maine bhi {bot_choice} kiya, Draw!")
    elif (user == "rock" and bot_choice == "scissors") or (user == "paper" and bot_choice == "rock") or (user == "scissors" and bot_choice == "paper"):
        await ctx.send(f"Maine {bot_choice} kiya, Tu jeet gaya!")
    else:
        await ctx.send(f"Maine {bot_choice} kiya, Tu haar gaya 😂")
@bot.command()
async def avatar(ctx, member: discord.Member = None):
    member = member or ctx.author
    embed = discord.Embed(title=f"{member.name} ka Avatar")
    embed.set_image(url=member.display_avatar.url)
    await ctx.send(embed=embed)
@bot.command()
async def userinfo(ctx, member: discord.Member = None):
    member = member or ctx.author
    embed = discord.Embed(title=f"{member.name} ki Info")
    embed.add_field(name="Name", value=member.name)
    embed.add_field(name="ID", value=str(member.id))
    embed.add_field(name="Joined", value=str(member.joined_at))
    embed.set_thumbnail(url=member.display_avatar.url)
    await ctx.send(embed=embed)
@bot.command()
async def serverinfo(ctx):
    g = ctx.guild
    embed = discord.Embed(title=f"{g.name}")
    embed.add_field(name="Members", value=str(g.member_count))
    embed.add_field(name="Owner", value=str(g.owner))
    embed.add_field(name="Channels", value=str(len(g.channels)))
    await ctx.send(embed=embed)
@bot.command()
@commands.has_permissions(manage_messages=True)
async def clear(ctx, amount: int = 5):
    await ctx.channel.purge(limit=amount + 1)
    await ctx.send(f"{amount} msg uda diye 🔥")
@bot.command()
@commands.has_permissions(kick_members=True)
async def kick(ctx, member: discord.Member, *, reason="No reason"):
    await member.kick(reason=reason)
    await ctx.send(f"{member.mention} ko kick kar diya 👋")
@bot.command()
@commands.has_permissions(ban_members=True)
async def ban(ctx, member: discord.Member, *, reason="No reason"):
    await member.ban(reason=reason)
    await ctx.send(f"{member.mention} ko ban kar diya 🔨")
print("TOKEN CHECK:", len(DISCORD_TOKEN) if DISCORD_TOKEN else "TOKEN NAHI MILA")
bot.run(DISCORD_TOKEN)
