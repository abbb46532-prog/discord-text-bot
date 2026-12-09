import os
import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"機器人已登入：{bot.user}")
    try:
        synced = await bot.tree.sync()
        print(f"已同步 {len(synced)} 個指令")
    except Exception as e:
        print(f"同步指令失敗：{e}")

# 用 name_localizations 讓 Discord 介面上顯示中文指令名稱
@bot.tree.command(name="meow", description="回傳 喵", name_localizations={discord.Locale.traditional_chinese: "喵"})
async def meow(interaction: discord.Interaction):
    await interaction.response.send_message("喵")

@bot.tree.command(name="meow-meow", description="回傳 喵喵", name_localizations={discord.Locale.traditional_chinese: "喵喵"})
async def meow_meow(interaction: discord.Interaction):
    await interaction.response.send_message("喵喵")

@bot.tree.command(name="meow-meow-meow", description="回傳 喵喵喵", name_localizations={discord.Locale.traditional_chinese: "喵喵喵"})
async def meow_meow_meow(interaction: discord.Interaction):
    await interaction.response.send_message("喵喵喵")

@bot.tree.command(name="say", description="自訂文字", name_localizations={discord.Locale.traditional_chinese: "自訂"})
async def say(interaction: discord.Interaction, text: str):
    await interaction.response.send_message(text)

TOKEN = os.getenv("DISCORD_TOKEN")
if TOKEN:
    bot.run(TOKEN)
else:
    print("錯誤：找不到 DISCORD_TOKEN 環境變數")
    
