# =====================================================
# bot.py — 自助領身分組（精簡穩定版）
# =====================================================

import discord
import os

# =====================================================
# Token / 基本設定
# =====================================================

TOKEN = os.getenv("DISCORD_TOKEN")
if not TOKEN:
    raise RuntimeError("❌ DISCORD_TOKEN 沒有設定到環境變數")

GUILD_ID = 1428004541340717058

# =====================================================
# Bot
# =====================================================

intents = discord.Intents.default()
intents.members = True
bot = discord.Bot(intents=intents)

# =====================================================
# 身分組按鈕
# =====================================================

class RoleView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)

    @discord.ui.button(label="最強眾神-軍團成員", style=discord.ButtonStyle.primary)
    async def role1(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.defer(ephemeral=True)
        role = interaction.guild.get_role(1428021750846718104)

        try:
            if role in interaction.user.roles:
                await interaction.user.remove_roles(role)
                await interaction.followup.send("❌ 已移除「軍團成員」", ephemeral=True)
            else:
                await interaction.user.add_roles(role)
                await interaction.followup.send("✅ 已領取「軍團成員」", ephemeral=True)
        except Exception as e:
            await interaction.followup.send(f"❌ 發生錯誤：{e}", ephemeral=True)

    @discord.ui.button(label="摯友-觀戰/副本/聖域夥伴", style=discord.ButtonStyle.secondary)
    async def role2(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.defer(ephemeral=True)
        role = interaction.guild.get_role(1428038147094085743)

        try:
            if role in interaction.user.roles:
                await interaction.user.remove_roles(role)
                await interaction.followup.send("❌ 已移除「摯友」", ephemeral=True)
            else:
                await interaction.user.add_roles(role)
                await interaction.followup.send("✅ 已領取「摯友」", ephemeral=True)
        except Exception as e:
            await interaction.followup.send(f"❌ 發生錯誤：{e}", ephemeral=True)

# =====================================================
# 發送身分組面板
# =====================================================

@bot.slash_command(name="身分組", description="領取身分組", guild_ids=[GUILD_ID])
async def send_role_panel(ctx):

    intro_text = (
        "請仔細閱讀並選擇身分組\n"
        "1️⃣ 選擇身分組才看的到頻道‼️\n"
        "最強眾神-軍團成員\n"
        "摯友-副本/聖域/觀戰好朋友\n\n"
        "2️⃣ 軍團成員更改伺服器名稱\n"
        "本人暱稱-職業/遊戲ID\n"
        "範例 小妮-治癒/窩肆妮妮\n\n"
        "3️⃣ 軍團成員至頻道📚-重點公告區\n"
        "最上方綜合EXCEL填寫基本資料"
    )

    embed = discord.Embed(
        title="請仔細閱讀並選擇身分組",
        description=intro_text,
        color=0xE74C3C
    )

    await ctx.respond(embed=embed, view=RoleView())

# =====================================================
# 啟動（讓按鈕永久有效）
# =====================================================

@bot.event
async def on_ready():
    bot.add_view(RoleView())  # ⭐ 必加
    print(f"✅ 已登入 {bot.user}")

bot.run(TOKEN)