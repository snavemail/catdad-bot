import discord
from discord.ext import commands
import os

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)
token = os.getenv("BOT_TOKEN")


@bot.event
async def on_ready():
    print(f"Logged in as {bot.user.name}")


@bot.command()
async def hello(ctx):
    await ctx.send("Hello, Cat Dads!")


bot.run(token)
