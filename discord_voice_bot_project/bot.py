import discord
from discord.ext import commands
import os

# ===== USTAWIENIA (uzupełnij w Railway jako zmienne środowiskowe) =====
TOKEN = os.environ.get("DISCORD_TOKEN")
GUILD_ID = int(os.environ.get("GUILD_ID", 0))
VOICE_CHANNEL_ID = int(os.environ.get("VOICE_CHANNEL_ID", 0))

intents = discord.Intents.default()
intents.guilds = True
intents.voice_states = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"Zalogowano jako {bot.user}")
    guild = bot.get_guild(GUILD_ID)
    if guild:
        channel = guild.get_channel(VOICE_CHANNEL_ID)
        if channel and isinstance(channel, discord.VoiceChannel):
            if not bot.voice_clients:
                await channel.connect()
                print(f"Dołączyłem do kanału {channel.name}!")
        else:
            print("Nie znaleziono kanału głosowego!")
    else:
        print("Nie znaleziono serwera!")

bot.run(TOKEN)
