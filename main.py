import discord
import os
import requests

DISCORD_TOKEN = os.getenv("DISCORD_TOKEN")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

intents = discord.Intents.default()
intents.message_content = True
client = discord.Client(intents=intents)

def ask_gemini(prompt):
    try:
        url = "https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent?key=" + str(GEMINI_API_KEY)
        payload = {"contents": [{"parts": [{"text": prompt}]}]}
        res = requests.post(url, json=payload, timeout=20)
        data = res.json()
        if "candidates" not in data:
            return "Gemini Error: " + str(data)
        return data["candidates"][0]["content"]["parts"][0]["text"]
    except Exception as e:
        return "Error aa gaya: " + str(e)

@client.event
async def on_ready():
    print("Bot Online: " + str(client.user))

@client.event
async def on_message(message):
    if message.author == client.user:
        return
    if client.user in message.mentions:
        prompt = "Tu Xavier hai, ek desi funny dost hai. User ne bola: " + message.content
        reply = ask_gemini(prompt)
        await message.reply(reply)

client.run(DISCORD_TOKEN)
