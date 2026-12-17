import discord,os,requests,random,urllib.parse
from flask import Flask
from threading import Thread
from discord.ext import commands
T=os.getenv("DISCORD_TOKEN");K=os.getenv("POLLI_KEY")
app=Flask(__name__)
@app.route('/')
def home(): return "Online"
def rf(): app.run(host="0.0.0.0",port=int(os.getenv("PORT",10000)))
Thread(target=rf).start()
i=discord.Intents.default();i.message_content=True;i.members=True;i.guilds=True
bot=commands.Bot(command_prefix=commands.when_mentioned,intents=i,help_command=None)
def ask(m):
 try:
  h={"Authorization":f"Bearer {K}","Content-Type":"application/json"}
  d={"model":"openai/gpt-5.4-nano","messages":[{"role":"system","content":"Tu BaDBoYs-BoT hai, funny Hinglish me short jawab de."},{"role":"user","content":m}],"max_tokens":300}
  r=requests.post("https://gen.pollinations.ai/v1/chat/completions",headers=h,json=d,timeout=60)
  if r.status_code==200: return r.json()["choices"][0]["message"]["content"].strip()
 except: pass
 return None
@bot.event
async def on_ready(): print("Online",bot.user); await bot.change_presence(activity=discord.Game(name="Tag karo"))
@bot.event
async def on_message(m):
 if m.author==bot.user: return
 if bot.user in m.mentions:
  c=m.content
  for x in m.mentions: c=c.replace(f"<@{x.id}>","").replace(f"<@!{x.id}>","").strip()
  if c=="": await m.reply((ask("hi bola") or "Haan bol bhai")[:2000]); return
  fw=c.split()[0].lower()
  if fw not in ["help","ping","ai","roast","joke","quote","meme","truth","dare","coin","dice","rps","8ball","avatar","userinfo","serverinfo","say","badboys","owner","ship","gay","pp","love","clear","kick","ban"]:
   await m.reply((ask(c) or "Fir try kar")[:2000]); return
 await bot.process_commands(m)
@bot.command()
async def help(c):
 await c.send("Tag karke chalao: @Bot hi, @Bot roast @banda, @Bot joke, @Bot meme, @Bot truth, @Bot dare, @Bot ship @a @b, @Bot gay @banda, @Bot pp @banda, @Bot love @banda, @Bot coin, @Bot dice, @Bot rps rock, @Bot 8ball sawal?, @Bot avatar, @Bot userinfo, @Bot serverinfo, @Bot ping, @Bot say hi, @Bot badboys, @Bot owner, @Bot clear 5, @Bot kick @banda, @Bot ban @banda")
@bot.command()
async def badboys(c): await c.send("BaDBoYs-BoT AA GAYA!")
@bot.command()
async def owner(c): await c.send("Mera Malik Adhyayan hai King!")
@bot.command()
async def ping(c): await c.send(f"Pong {round(bot.latency*1000)}ms")
@bot.command()
async def say(c,*,t=None): await c.send(t or "Kya bolu?")
@bot.command()
async def ai(c,*,q=None):
 await c.send((ask(q) or "Fir try kar")[:2000] if q else "Sawal puch")
@bot.command()
async def roast(c,m:discord.Member=None):
 t=m.mention if m else c.author.mention; await c.send((ask(f"{t} ko funny roast kar Hinglish me") or f"{t} WiFi bhi tujhe dekh ke bhag jata hai")[:2000])
@bot.command()
async def joke(c): await c.send((ask("Ek funny Hinglish joke suna 2 line me") or "Chai me makkhi bola tu bhi aaya?")[:2000])
@bot.command()
async def quote(c): await c.send((ask("Ek BaDBoYs motivational quote de Hinglish me") or "BaDBoYs kabhi haar nahi maante")[:2000])
@bot.command()
async def meme(c):
 try:
  d=requests.get("https://meme-api.com/gimme",timeout=10).json(); e=discord.Embed(title=d.get("title")); e.set_image(url=d.get("url")); await c.send(embed=e)
 except: await c.send("Meme fail")
@bot.command(name="8ball")
async def b8(c,*,q=None): await c.send(random.choice(["Haan bilkul","Nahi bhai","Pakka 100%","Mushkil hai"]) if q else "Sawal puch")
@bot.command()
async def truth(c): await c.send("Truth: "+(ask("Ek funny Truth de Hinglish me") or "Tera crush kaun hai?")[:2000])
@bot.command()
async def dare(c): await c.send("Dare: "+(ask("Ek funny Dare de Hinglish me") or "DP badal de 1 din ke liye")[:2000])
@bot.command()
async def coin(c): await c.send(random.choice(["Heads Jeet gaya","Tails Haar gaya"]))
@bot.command()
async def dice(c): await c.send(f"Dice {random.randint(1,6)}")
@bot.command()
async def rps(c,ch=None):
 b=random.choice(["rock","paper","scissors"]); u=(ch or "").lower()
 await c.send(f"Maine {b} kiya, {'Draw' if u==b else 'Tu jeeta' if (u=='rock' and b=='scissors') or (u=='paper' and b=='rock') or (u=='scissors' and b=='paper') else 'Tu haara'}")
@bot.command()
async def avatar(c,m:discord.Member=None):
 m=m or c.author; e=discord.Embed(title=m.name); e.set_image(url=m.display_avatar.url); await c.send(embed=e)
@bot.command()
async def userinfo(c,m:discord.Member=None):
 m=m or c.author; await c.send(f"{m.name} ID {m.id} Joined {m.joined_at}")
@bot.command()
async def serverinfo(c): await c.send(f"{c.guild.name} Members {c.guild.member_count}")
@bot.command()
async def ship(c,a:discord.Member=None,b:discord.Member=None):
 p=random.randint(0,100); await c.send(f"{a.mention} + {b.mention} = {p}% {'Shaadi pakki' if p>80 else 'Dosti sahi' if p>40 else 'Chance nahi'}" if a and b else "2 ko tag kar")
@bot.command()
async def gay(c,m:discord.Member=None): m=m or c.author; await c.send(f"{m.mention} {random.randint(0,100)}% gay")
@bot.command()
async def pp(c,m:discord.Member=None):
 m=m or c.author; s=random.randint(0,15); await c.send(f"{m.mention} pp 8{'='*s}D {s}cm")
@bot.command()
async def love(c,m:discord.Member=None): m=m or c.author; await c.send(f"{c.author.mention} + {m.mention} = {random.randint(0,100)}% Love")
@bot.command()
@commands.has_permissions(manage_messages=True)
async def clear(c,n:int=5): await c.channel.purge(limit=n+1); await c.send(f"{n} msg udaye")
@bot.command()
@commands.has_permissions(kick_members=True)
async def kick(c,m:discord.Member): await m.kick(); await c.send(f"{m.mention} kick")
@bot.command()
@commands.has_permissions(ban_members=True)
async def ban(c,m:discord.Member): await m.ban(); await c.send(f"{m.mention} ban")
bot.run(T)
