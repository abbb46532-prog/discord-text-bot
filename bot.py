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

# 指令一：meow -> 回傳「喵」 (設定為私人隱藏訊息)
@bot.tree.command(name="meow", description="喵")
async def meow(interaction: discord.Interaction):
    await interaction.response.send_message("喵", ephemeral=True)

# 指令二：meow_meow -> 回傳「喵喵」 (設定為私人隱藏訊息)
@bot.tree.command(name="meow_meow", description="喵喵")
async def meow_meow(interaction: discord.Interaction):
    await interaction.response.send_message("喵喵", ephemeral=True)

# 指令三：meow_meow_meow -> 回傳「喵喵喵」 (設定為私人隱藏訊息)
@bot.tree.command(name="meow_meow_meow", description="喵喵喵")
async def meow_meow_meow(interaction: discord.Interaction):
    await interaction.response.send_message("喵喵喵", ephemeral=True)

# 指令四：say -> 自訂文字 (設定為私人隱藏訊息)
@bot.tree.command(name="say", description="自訂")
async def say(interaction: discord.Interaction, text: str):
    await interaction.response.send_message(text, ephemeral=True)

TOKEN = os.getenv("DISCORD_TOKEN")
if TOKEN:
    bot.run(TOKEN)
else:
    print("錯誤：找不到 DISCORD_TOKEN 環境變數")
