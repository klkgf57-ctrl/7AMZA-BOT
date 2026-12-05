
import discord
from discord.ext import commands
import database
import os

TOKEN = os.getenv("DISCORD_TOKEN")

intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(
    command_prefix="!",    intents=intents,
    help_command=None
)


@bot.event
async def on_ready():
    print(f"7AMZA BOT ONLINE: {bot.user}")


@bot.command(name="رصيدي")
async def balance(ctx):
    user = database.get_user(ctx.author.id)
    embed = discord.Embed(
        title="💰 محفظة 7AMZA",
        description=f"رصيدك: **{user[1]:,} HamzaCoins**",
        color=0x5865F2
    )
    await ctx.send(embed=embed)


@bot.command(name="يومي")
@commands.cooldown(1, 86400, commands.BucketType.user)
async def daily(ctx):
    database.add_coins(ctx.author.id, 500)
    user = database.get_user(ctx.author.id)
    await ctx.send(
        f"🎁 حصلت على **500 HamzaCoins**!\n"
        f"💰 رصيدك: **{user[1] + 500:,}**"
    )


@bot.command(name="ملفي")
async def profile(ctx):
    user = database.get_user(ctx.author.id)
    embed = discord.Embed(
        title=f"👤 ملف {ctx.author.display_name}",
        color=0x5865F2
    )
    embed.set_thumbnail(url=ctx.author.display_avatar.url)
    embed.add_field(name="💰 العملات", value=f"{user[1]:,}")
    embed.add_field(name="⭐ المستوى", value=user[3])
    embed.add_field(name="✨ الخبرة", value=user[2])
    await ctx.send(embed=embed)


@bot.command(name="مساعدة")
async def help_command(ctx):
    embed = discord.Embed(
        title="🌟 أوامر 7AMZA",
        description=(
            "`!رصيدي` عرض رصيدك\n"
            "`!يومي` مكافأتك اليومية\n"
            "`!ملفي` عرض ملفك الشخصي\n"
            "`!مساعدة` عرض الأوامر"
        ),
        color=0x5865F2
    )
    await ctx.send(embed=embed)


@bot.event
async def on_command_error(ctx, error):
    if isinstance(error, commands.CommandOnCooldown):
        await ctx.send(
            f"⏳ انتظر {int(error.retry_after)} ثانية للمكافأة اليومية."
        )
    elif isinstance(error, commands.CommandNotFound):
        return
    else:
        print("Command error:", repr(error))


if not TOKEN:
    raise RuntimeError("DISCORD_TOKEN is missing!")

bot.run(TOKEN)

