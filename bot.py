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
        print(f"已成功同步 {len(synced)} 個指令")
    except Exception as e:
        print(f"同步指令失敗：{e}")

@bot.event
async def on_ready():
    print(f"機器人已登入：{bot.user}")
    try:
        synced = await bot.tree.sync()
        print(f"已同步 {len(synced)} 個指令")
    except Exception as e:
        print(f"同步指令失敗：{e}")

# 指令一：喵1 -> 回傳「喵」
@bot.tree.command(name="喵1", description="讓機器人叫一聲")
async def miao1(interaction: discord.Interaction):
    await interaction.response.send_message("喵")

# 指令二：喵2 -> 回傳「喵喵」
@bot.tree.command(name="喵2", description="讓機器人叫兩聲")
async def miao2(interaction: discord.Interaction):
    await interaction.response.send_message("喵喵")

# 指令三：喵3 -> 回傳「喵喵喵」
@bot.tree.command(name="喵3", description="讓機器人叫三聲")
async def miao3(interaction: discord.Interaction):
    await interaction.response.send_message("喵喵喵")

TOKEN = os.getenv("DISCORD_TOKEN")
if TOKEN:
    bot.run(TOKEN)
else:
    print("錯誤：找不到 DISCORD_TOKEN 環境變數")

