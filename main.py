import discord
from discord.ext import commands, tasks

intents = discord.Intents.default()
intents.message_content = True
# Discord Bot
bot = commands.Bot(command_prefix='!', intents=intents)

# Token
token = ''

# Event handler for when the bot is ready
@bot.event
async def on_ready():
    print(f'{bot.user.name} has connected to Discord!')

'''
Init: open token file and set token
'''
with open("token.txt", "r") as f:
    token = f.readline()
    print(f"Read token: {token}")


bot.run(token)

