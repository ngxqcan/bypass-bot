import discord
from discord.ext import commands
from discord import app_commands
import aiohttp
import os
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("DISCORD_TOKEN")
API_KEY = os.getenv("TIREX_API_KEY", "tirex-678f52347c")  # Key mặc định từ ảnh

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)
tree = bot.tree

TIREX_API_BASE = "https://tirex-api.vercel.app/bypass"

# ── Slash command: /bypass ──────────────────────────────────────────────────

@tree.command(name="bypass", description="Bypass shortlink (Workink, Linkvertise)")
@app_commands.describe(url="Link cần bypass (Workink hoặc Linkvertise)")
async def bypass(interaction: discord.Interaction, url: str):
    await interaction.response.defer(thinking=True)

    params = {"key": API_KEY, "url": url}

    async with aiohttp.ClientSession() as session:
        try:
            async with session.get(TIREX_API_BASE, params=params, timeout=aiohttp.ClientTimeout(total=30)) as resp:
                data = await resp.json()
        except aiohttp.ClientConnectorError:
            await interaction.followup.send(
                embed=error_embed("❌ Không thể kết nối đến Tirex API. Server có thể đang offline.")
            )
            return
        except Exception as e:
            await interaction.followup.send(embed=error_embed(f"❌ Lỗi không xác định: `{e}`"))
            return

    if data.get("status") == "success":
        result_url = data.get("result", "Không có kết quả")
        time_taken = data.get("time_taken", "N/A")
        bypass_count = data.get("bypass_count", "N/A")

        embed = discord.Embed(
            title="✅ Bypass thành công!",
            color=0x2ECC71
        )
        embed.add_field(name="🔗 Link gốc", value=f"`{url}`", inline=False)
        embed.add_field(name="🎯 Kết quả", value=f"[Nhấn vào đây]({result_url})\n`{result_url}`", inline=False)
        embed.add_field(name="⏱️ Thời gian", value=time_taken, inline=True)
        embed.add_field(name="📊 Tổng bypass", value=str(bypass_count), inline=True)
        embed.set_footer(text="Powered by Tirex API • Made by dyrian")
        await interaction.followup.send(embed=embed)
    else:
        msg = data.get("message") or data.get("error") or str(data)
        await interaction.followup.send(embed=error_embed(f"❌ Bypass thất bại: `{msg}`"))


# ── Prefix command: !bypass ─────────────────────────────────────────────────

@bot.command(name="bypass", help="Bypass shortlink  —  !bypass <url>")
async def bypass_prefix(ctx: commands.Context, *, url: str = None):
    if not url:
        await ctx.reply("❓ Cách dùng: `!bypass <url>`")
        return

    async with ctx.typing():
        params = {"key": API_KEY, "url": url}
        async with aiohttp.ClientSession() as session:
            try:
                async with session.get(TIREX_API_BASE, params=params, timeout=aiohttp.ClientTimeout(total=30)) as resp:
                    data = await resp.json()
            except Exception as e:
                await ctx.reply(embed=error_embed(f"❌ Lỗi: `{e}`"))
                return

    if data.get("status") == "success":
        result_url = data.get("result", "Không có kết quả")
        time_taken = data.get("time_taken", "N/A")
        embed = discord.Embed(title="✅ Bypass thành công!", color=0x2ECC71)
        embed.add_field(name="🔗 Link gốc", value=f"`{url}`", inline=False)
        embed.add_field(name="🎯 Kết quả", value=f"[Nhấn vào đây]({result_url})\n`{result_url}`", inline=False)
        embed.add_field(name="⏱️ Thời gian", value=time_taken, inline=True)
        embed.set_footer(text="Powered by Tirex API")
        await ctx.reply(embed=embed)
    else:
        msg = data.get("message") or data.get("error") or str(data)
        await ctx.reply(embed=error_embed(f"❌ Bypass thất bại: `{msg}`"))


# ── Helper ───────────────────────────────────────────────────────────────────

def error_embed(description: str) -> discord.Embed:
    return discord.Embed(description=description, color=0xE74C3C)


# ── Events ───────────────────────────────────────────────────────────────────

@bot.event
async def on_ready():
    await tree.sync()
    await bot.change_presence(
        activity=discord.Activity(
            type=discord.ActivityType.watching,
            name="/bypass | !bypass"
        )
    )
    print(f"✅ Bot đã online: {bot.user} (ID: {bot.user.id})")
    print(f"   Slash commands đã sync!")


if __name__ == "__main__":
    if not TOKEN:
        print("❌ Thiếu DISCORD_TOKEN trong file .env!")
    else:
        bot.run(TOKEN)
