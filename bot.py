import os
import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True

# 設定指令前綴為 "!"
bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"機器人已登入：{bot.user}")

# 使用 !meow
@bot.command(name="meow")
async def meow(ctx):
    await ctx.send("喵")

# 使用 !meow_meow
@bot.command(name="meow_meow")
async def meow_meow(ctx):
    await ctx.send("喵喵")

# 使用 !meow_meow_meow
@bot.command(name="meow_meow_meow")
async def meow_meow_meow(ctx):
    await ctx.send("喵喵喵")

# 使用 !say 自訂文字
@bot.command(name="say")
async def say(ctx, *, text: str):
    await ctx.send(text)

TOKEN = os.getenv("DISCORD_TOKEN")
if TOKEN:
    bot.run(TOKEN)
else:
    print("錯誤：找不到 DISCORD_TOKEN 環境變數")
