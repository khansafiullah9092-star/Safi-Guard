import discord
from discord.ext import commands, tasks
from collections import defaultdict
import time
import os
import re
from flask import Flask
from threading import Thread
import datetime

# ==========================================================
#   1. ANIMATED 24/7 KEEP-ALIVE WEB DASHBOARD
# ==========================================================
app = Flask('')
START_TIME = time.time()

DASHBOARD_HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Safi Guard • Safi_bluetick</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; font-family: 'Segoe UI', system-ui, sans-serif; }
        body {
            min-height: 100vh;
            background: radial-gradient(circle at 20% 20%, #1e1b4b 0%, #090d16 55%, #020617 100%);
            color: #e2e8f0;
            display: flex;
            align-items: center;
            justify-content: center;
            overflow: hidden;
            position: relative;
        }
        .grid-bg {
            position: fixed;
            inset: -100%;
            width: 300%;
            height: 300%;
            background-image:
                linear-gradient(rgba(34, 211, 238, 0.06) 1px, transparent 1px),
                linear-gradient(90deg, rgba(168, 85, 247, 0.06) 1px, transparent 1px);
            background-size: 45px 45px;
            animation: drift 24s linear infinite;
            z-index: 0;
        }
        @keyframes drift {
            0% { transform: translate(0, 0) rotate(0deg); }
            100% { transform: translate(-45px, -45px) rotate(1deg); }
        }
        .orb {
            position: fixed;
            border-radius: 50%;
            filter: blur(90px);
            opacity: 0.35;
            z-index: 0;
            animation: orbFloat 9s ease-in-out infinite alternate;
        }
        .orb-1 { width: 280px; height: 280px; background: #22d3ee; top: 8%; left: 12%; }
        .orb-2 { width: 320px; height: 320px; background: #a855f7; bottom: 10%; right: 12%; animation-delay: 2s; }
        @keyframes orbFloat {
            0% { transform: translateY(0px) scale(1); }
            100% { transform: translateY(-25px) scale(1.08); }
        }
        .card {
            position: relative;
            z-index: 2;
            width: 92%;
            max-width: 520px;
            padding: 2.5rem 2rem;
            border-radius: 24px;
            background: rgba(15, 23, 42, 0.65);
            backdrop-filter: blur(18px);
            -webkit-backdrop-filter: blur(18px);
            border: 1px solid rgba(34, 211, 238, 0.28);
            box-shadow: 0 20px 60px rgba(0, 0, 0, 0.6), 0 0 35px rgba(34, 211, 238, 0.14);
            text-align: center;
        }
        .shield-wrap {
            width: 84px;
            height: 84px;
            margin: 0 auto 1rem;
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            background: rgba(34, 211, 238, 0.1);
            border: 1px solid rgba(34, 211, 238, 0.4);
            box-shadow: 0 0 25px rgba(34, 211, 238, 0.35);
            animation: pulseShield 2.6s infinite;
        }
        .shield-icon { font-size: 2.6rem; }
        @keyframes pulseShield {
            0%, 100% { transform: scale(1); box-shadow: 0 0 20px rgba(34, 211, 238, 0.3); }
            50% { transform: scale(1.06); box-shadow: 0 0 38px rgba(168, 85, 247, 0.55); }
        }
        h1 {
            font-size: 1.8rem;
            font-weight: 800;
            letter-spacing: 1.2px;
            background: linear-gradient(90deg, #22d3ee, #c084fc, #34d399, #22d3ee);
            background-size: 300% auto;
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            animation: gradientFlow 5s linear infinite;
        }
        @keyframes gradientFlow {
            0% { background-position: 0% center; }
            100% { background-position: 300% center; }
        }
        .subtitle { margin-top: 0.4rem; font-size: 0.9rem; color: #94a3b8; }
        .badge {
            display: inline-flex;
            align-items: center;
            gap: 8px;
            margin-top: 1rem;
            padding: 6px 16px;
            border-radius: 999px;
            background: rgba(16, 185, 129, 0.14);
            border: 1px solid rgba(52, 211, 153, 0.45);
            color: #6ee7b7;
            font-size: 0.82rem;
            font-weight: 700;
            letter-spacing: 0.5px;
        }
        .dot {
            width: 8px;
            height: 8px;
            border-radius: 50%;
            background: #34d399;
            box-shadow: 0 0 10px #34d399;
            animation: ping 1.4s infinite;
        }
        @keyframes ping {
            0%, 100% { opacity: 1; transform: scale(1); }
            50% { opacity: 0.35; transform: scale(0.8); }
        }
        .grid-stats {
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 10px;
            margin-top: 1.6rem;
        }
        .box {
            background: rgba(2, 6, 23, 0.65);
            border: 1px solid rgba(148, 163, 184, 0.16);
            border-radius: 14px;
            padding: 12px 8px;
        }
        .box-title { font-size: 0.68rem; color: #94a3b8; text-transform: uppercase; letter-spacing: 0.6px; }
        .box-val { margin-top: 5px; font-size: 0.95rem; font-weight: 700; color: #f8fafc; }
        .creator-box {
            margin-top: 1.6rem;
            padding-top: 1.2rem;
            border-top: 1px solid rgba(148, 163, 184, 0.16);
            font-size: 0.88rem;
            color: #cbd5e1;
        }
        .creator-name {
            color: #22d3ee;
            font-weight: 800;
            text-shadow: 0 0 12px rgba(34, 211, 238, 0.65);
        }
        @media (max-width: 480px) {
            .grid-stats { grid-template-columns: 1fr; }
        }
    </style>
</head>
<body>
    <div class="grid-bg"></div>
    <div class="orb orb-1"></div>
    <div class="orb orb-2"></div>

    <div class="card">
        <div class="shield-wrap"><span class="shield-icon">🛡️</span></div>
        <h1>SAFI GUARD</h1>
        <p class="subtitle">24/7 Anti-Nuke, Auto-Mod &amp; Security Shield</p>
        <div class="badge"><span class="dot"></span> ONLINE &amp; MONITORING</div>

        <div class="grid-stats">
            <div class="box">
                <div class="box-title">Nuke Limit</div>
                <div class="box-val" style="color:#22d3ee;">3 / 60s</div>
            </div>
            <div class="box">
                <div class="box-title">Spam Timeout</div>
                <div class="box-val" style="color:#34d399;">1 Hour</div>
            </div>
            <div class="box">
                <div class="box-title">Gaali Limit</div>
                <div class="box-val" style="color:#c084fc;">3 Strikes</div>
            </div>
        </div>

        <div class="creator-box">
            Built with precision by <span class="creator-name">Safi_bluetick</span> ⚡
        </div>
    </div>

    <script>
        const startSec = Math.floor(Date.now() / 1000);
        function updateClock() {
            const elapsed = Math.max(0, Math.floor(Date.now() / 1000) - startSec);
            const h = String(Math.floor(elapsed / 3600)).padStart(2, '0');
            const m = String(Math.floor((elapsed % 3600) / 60)).padStart(2, '0');
            const s = String(elapsed % 60).padStart(2, '0');
            document.getElementById('uptime').textContent = `${h}:${m}:${s}`;
        }
        setInterval(updateClock, 1000);
        updateClock();
    </script>
</body>
</html>
"""

@app.route('/')
def home():
    return DASHBOARD_HTML

def run_web():
    port = int(os.getenv("PORT", 8080))
    app.run(host="0.0.0.0", port=port, debug=False, use_reloader=False)

def keep_alive():
    t = Thread(target=run_web, daemon=True)
    t.start()

# ==========================================================
#   2. DISCORD BOT CONFIGURATION & AUTO-MOD LISTS
# ==========================================================
intents = discord.Intents.default()
intents.members = True
intents.guilds = True
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents, help_command=None)

# Anti-Nuke Settings
BAN_LIMIT = 3
TIME_WINDOW = 60

# Spam Settings -> 1 Hour (3600 seconds) Timeout
SPAM_LIMIT = 5
SPAM_WINDOW = 6
SPAM_TIMEOUT_SECONDS = 3600

# Gaali Strike Settings -> Warn 1, Warn 2, Ban on 3rd
GAALI_BAN_STRIKES = 3

env_log_id = os.getenv("LOG_CHANNEL_ID", "0").strip()
LOG_CHANNEL_ID = int(env_log_id) if env_log_id.isdigit() else 0

nuke_tracker = defaultdict(list)
spam_tracker = defaultdict(list)
gaali_strikes = defaultdict(int)  # {user_id: strike_count}

# Hacking / Stealer / Phishing / Malware Link & Keyword Indicators
URL_PATTERN = re.compile(r"https?://\S+|www\.\S+", re.IGNORECASE)
HACK_KEYWORDS = [
    "grabber", "token-logger", "tokenlogger", "cookie-logger", "cookielogger",
    "stealer", "infostealer", "rat", "trojan", "keylogger", "malware",
    "exploit", "cracked-cheat", "cheat-loader", "aimbot-crack", "free-nitro-hack",
    "discord-hack", "account-hack", "phish", "phishing", "payload", "backdoor",
    "bypass-2fa", "2fa-bypass", "session-stealer", "roblox-cookie", "minecraft-alt-gen-hack"
]

# Gaali Word List (English, Urdu/Roman Urdu, Hinglish common profanity)
# Apni zaroorat ke mutabiq words add/remove kar sakte ho
GAALI_WORDS = [
    "fuck", "bitch", "bastard", "asshole", "dick", "slut", "whore", "idiot",
    "madarchod", "bhenchod", "bhosdike", "chutiya", "bc", "mc", "bsdk",
    "harami", "kutta", "kutti", "gandu", "randi", "laudu", "lund", "gaand"
]

PRESENCES = [
    discord.Activity(type=discord.ActivityType.watching, name="🛡️ Safi Guard | 24/7"),
    discord.Activity(type=discord.ActivityType.listening, name="⚡ 3 Ban/Kick = Auto-Ban"),
    discord.Activity(type=discord.ActivityType.playing, name="💻 Made by Safi_bluetick"),
]

@tasks.loop(seconds=10)
async def cycle_presence():
    activity = PRESENCES[cycle_presence.current_loop % len(PRESENCES)]
    await bot.change_presence(activity=activity, status=discord.Status.online)

@bot.event
async def on_ready():
    print("==============================================")
    print("   🛡️ SAFI GUARD IS NOW ONLINE")
    print(f"   🤖 Bot Account : {bot.user}")
    print("   ⚡ Developer   : Safi_bluetick")
    print("==============================================")
    if not cycle_presence.is_running():
        cycle_presence.start()

async def log_event(guild, title, desc, color=0x22d3ee):
    if not guild or LOG_CHANNEL_ID == 0:
        return
    ch = guild.get_channel(LOG_CHANNEL_ID)
    if ch:
        embed = discord.Embed(
            title=title,
            description=desc,
            color=color,
            timestamp=datetime.datetime.now(datetime.timezone.utc)
        )
        embed.set_footer(text="⚡ Safi Guard • Developed by Safi_bluetick")
        await ch.send(embed=embed)

def contains_hacking_link(text: str) -> bool:
    lower = text.lower()
    has_url = bool(URL_PATTERN.search(lower))
    if not has_url:
        return False
    return any(word in lower for word in HACK_KEYWORDS)

def contains_gaali(text: str) -> bool:
    # Normalize text to catch obfuscations like f*ck, b.c., m.c.
    cleaned = re.sub(r"[^a-zA-Z0-9\s]", " ", text.lower())
    tokens = set(cleaned.split())
    for word in GAALI_WORDS:
        if word in tokens:
            return True
    # Check compact version for joined profanity like madarchod / bhenchod
    compact = re.sub(r"[^a-zA-Z0-9]", "", text.lower())
    for word in ["madarchod", "bhenchod", "bhosdike", "chutiya", "asshole", "bastard", "motherfucker"]:
        if word in compact:
            return True
    return False

# ==========================================================
#   3. ANTI-NUKE ENGINE (3 BAN/KICK = AUTO-BAN)
# ==========================================================
async def process_nuke_action(guild, actor, action_type):
    if not actor or actor.id in (guild.owner_id, bot.user.id):
        return

    now = time.time()
    nuke_tracker[actor.id] = [t for t in nuke_tracker[actor.id] if now - t < TIME_WINDOW]
    nuke_tracker[actor.id].append(now)

    if len(nuke_tracker[actor.id]) >= BAN_LIMIT:
        try:
            await guild.ban(
                actor,
                reason=f"Anti-Nuke: {BAN_LIMIT}+ {action_type}s in {TIME_WINDOW}s | Built by Safi_bluetick"
            )
            await log_event(
                guild,
                "🚨 ANTI-NUKE AUTO-BAN TRIGGERED",
                f"**User:** {actor.mention} (`{actor.id}`)\n"
                f"**Trigger:** `{len(nuke_tracker[actor.id])}` {action_type}s inside `{TIME_WINDOW}s`\n"
                f"**Result:** `BANNED FROM SERVER` 🔨",
                color=0xef4444
            )
            nuke_tracker[actor.id].clear()
        except discord.Forbidden:
            await log_event(
                guild,
                "⚠️ ANTI-NUKE PERMISSION ALERT",
                f"{actor.mention} crossed `{BAN_LIMIT}` {action_type}s, but I lack role hierarchy to ban them!\n"
                f"**Fix:** Move **Safi Guard** role above moderator roles.",
                color=0xf59e0b
            )

@bot.event
async def on_member_ban(guild, user):
    async for entry in guild.audit_logs(limit=1, action=discord.AuditLogAction.ban):
        if entry.target and entry.target.id == user.id:
            await process_nuke_action(guild, entry.user, "ban")
            break

@bot.event
async def on_member_remove(member):
    guild = member.guild
    async for entry in guild.audit_logs(limit=1, action=discord.AuditLogAction.kick):
        if (
            entry.target
            and entry.target.id == member.id
            and (datetime.datetime.now(datetime.timezone.utc) - entry.created_at).total_seconds() < 6
        ):
            await process_nuke_action(guild, entry.user, "kick")
            break

# ==========================================================
#   4. AUTO-MODERATION (HACKING LINK BAN, GAALI 3X, SPAM 1H)
# ==========================================================
@bot.event
async def on_message(message):
    if message.author.bot or not message.guild:
        return

    member = message.author
    is_privileged = (
        member.id == message.guild.owner_id
        or member.guild_permissions.administrator
        or member.guild_permissions.manage_messages
    )

    if not is_privileged:
        content = message.content or ""

        # A) Hacking / Malicious Link -> Instant Ban
        if contains_hacking_link(content):
            try:
                await message.delete()
            except discord.Forbidden:
                pass
            try:
                await message.guild.ban(
                    member,
                    reason="Auto-Mod: Sent hacking/malicious link | Safi Guard by Safi_bluetick"
                )
                await message.channel.send(
                    f"🔨 {member.mention} was **banned** for sending a hacking/suspicious link."
                )
                await log_event(
                    message.guild,
                    "🏴‍☠️ HACKING LINK AUTO-BAN",
                    f"**User:** {member.mention} (`{member.id}`)\n"
                    f"**Channel:** {message.channel.mention}\n"
                    f"**Action:** `INSTANT BAN` 🔨",
                    color=0xef4444
                )
            except discord.Forbidden:
                await log_event(
                    message.guild,
                    "⚠️ MISSING BAN PERMISSION",
                    f"Hacking link detected from {member.mention}, but role hierarchy is too low to ban.",
                    color=0xf59e0b
                )
            return

        # B) Gaali -> Warn #1, Warn #2, Ban on #3
        if contains_gaali(content):
            try:
                await message.delete()
            except discord.Forbidden:
                pass

            gaali_strikes[member.id] += 1
            strikes = gaali_strikes[member.id]

            if strikes < GAALI_BAN_STRIKES:
                await message.channel.send(
                    f"⚠️ {member.mention}, **Warning #{strikes}/{GAALI_BAN_STRIKES}**: Gaali / abusive language is not allowed! "
                    f"({GAALI_BAN_STRIKES - strikes} warning(s) left before auto-ban)."
                )
                await log_event(
                    message.guild,
                    f"⚠️ GAALI WARNING #{strikes}/{GAALI_BAN_STRIKES}",
                    f"**User:** {member.mention} (`{member.id}`)\n"
                    f"**Channel:** {message.channel.mention}\n"
                    f"**Strikes:** `{strikes}/{GAALI_BAN_STRIKES}`",
                    color=0xf59e0b
                )
            else:
                try:
                    await message.guild.ban(
                        member,
                        reason=f"Auto-Mod: Reached {GAALI_BAN_STRIKES} gaali warnings | Safi Guard by Safi_bluetick"
                    )
                    gaali_strikes[member.id] = 0
                    await message.channel.send(
                        f"🔨 {member.mention} reached **{GAALI_BAN_STRIKES}/3 gaali warnings** and has been **banned**."
                    )
                    await log_event(
                        message.guild,
                        "🔨 GAALI 3RD STRIKE AUTO-BAN",
                        f"**User:** {member.mention} (`{member.id}`)\n"
                        f"**Channel:** {message.channel.mention}\n"
                        f"**Action:** `BANNED AFTER 3 WARNINGS`",
                        color=0xef4444
                    )
                except discord.Forbidden:
                    await log_event(
                        message.guild,
                        "⚠️ MISSING BAN PERMISSION",
                        f"{member.mention} reached `{GAALI_BAN_STRIKES}` gaali strikes, but I cannot ban them due to role position.",
                        color=0xf59e0b
                    )
            return

        # C) Spam -> 1 Hour (3600s) Timeout
        now = time.time()
        uid = member.id
        spam_tracker[uid] = [t for t in spam_tracker[uid] if now - t < SPAM_WINDOW]
        spam_tracker[uid].append(now)

        if len(spam_tracker[uid]) >= SPAM_LIMIT:
            spam_tracker[uid].clear()
            try:
                await message.delete()
            except discord.Forbidden:
                pass
            try:
                until = discord.utils.utcnow() + datetime.timedelta(seconds=SPAM_TIMEOUT_SECONDS)
                await member.timeout(until, reason="Auto-Mod: Spamming (1 Hour Timeout) | Safi Guard")
                await message.channel.send(
                    f"⏳ {member.mention} has been given a **1 hour timeout** for spamming."
                )
                await log_event(
                    message.guild,
                    "⏳ SPAM AUTO-TIMEOUT (1 HOUR)",
                    f"**User:** {member.mention} (`{member.id}`)\n"
                    f"**Channel:** {message.channel.mention}\n"
                    f"**Duration:** `1 Hour (60 Minutes)`",
                    color=0xa855f7
                )
            except discord.Forbidden:
                await log_event(
                    message.guild,
                    "⚠️ MISSING TIMEOUT PERMISSION",
                    f"Spam detected from {member.mention}, but I lack `Moderate Members` permission or role hierarchy.",
                    color=0xf59e0b
                )
            return

    await bot.process_commands(message)

# ==========================================================
#   5. MODERATION & INFO COMMANDS
# ==========================================================
@bot.command(aliases=["info", "security", "help"])
async def about(ctx):
    uptime_sec = int(time.time() - START_TIME)
    hours, rem = divmod(uptime_sec, 3600)
    minutes, seconds = divmod(rem, 60)

    embed = discord.Embed(
        title="🛡️ Safi Guard • Security & Auto-Mod System",
        description="Automated 24/7 protection against nukers, spammers, abusive language, and malicious links.",
        color=0x22d3ee,
        timestamp=datetime.datetime.now(datetime.timezone.utc)
    )
    embed.add_field(name="🚨 Anti-Nuke", value=f"`{BAN_LIMIT}` Bans/Kicks in `{TIME_WINDOW}s` = **Auto-Ban**", inline=False)
    embed.add_field(name="⚠️ Gaali Rule", value="Warn #1 → Warn #2 → **Ban on #3**", inline=True)
    embed.add_field(name="⏳ Spam Rule", value="**1 Hour Timeout**", inline=True)
    embed.add_field(name="🏴‍☠️ Hack Links", value="**Instant Auto-Ban**", inline=True)
    embed.add_field(name="⏱️ Uptime", value=f"`{hours}h {minutes}m {seconds}s`", inline=True)
    embed.add_field(name="🏓 Ping", value=f"`{round(bot.latency * 1000)}ms`", inline=True)
    embed.add_field(name="🛠️ Mod Cmds", value="`!ban`, `!kick`, `!timeout`, `!lockdown`, `!unlock`", inline=False)
    embed.add_field(name="👨‍💻 Created By", value="**Safi_bluetick**", inline=False)
    embed.set_footer(text="⚡ Engineered & Designed by Safi_bluetick")
    await ctx.send(embed=embed)

@bot.command()
@commands.has_permissions(ban_members=True)
async def ban(ctx, member: discord.Member, *, reason="Violated server rules"):
    if member.id in (ctx.author.id, bot.user.id, ctx.guild.owner_id):
        await ctx.send("❌ You cannot ban this user.")
        return
    try:
        await member.ban(reason=f"{reason} | By {ctx.author} (Safi Guard)")
        await ctx.send(f"🔨 **{member}** has been banned. Reason: `{reason}`")
        await log_event(
            ctx.guild,
            "🔨 Member Banned",
            f"**User:** {member.mention} (`{member.id}`)\n**Moderator:** {ctx.author.mention}\n**Reason:** `{reason}`",
            0xef4444
        )
    except discord.Forbidden:
        await ctx.send("❌ Missing permission or role hierarchy to ban this user.")

@bot.command()
@commands.has_permissions(kick_members=True)
async def kick(ctx, member: discord.Member, *, reason="Violated server rules"):
    if member.id in (ctx.author.id, bot.user.id, ctx.guild.owner_id):
        await ctx.send("❌ You cannot kick this user.")
        return
    try:
        await member.kick(reason=f"{reason} | By {ctx.author} (Safi Guard)")
        await ctx.send(f"👢 **{member}** has been kicked. Reason: `{reason}`")
        await log_event(
            ctx.guild,
            "👢 Member Kicked",
            f"**User:** {member.mention} (`{member.id}`)\n**Moderator:** {ctx.author.mention}\n**Reason:** `{reason}`",
            0xf59e0b
        )
    except discord.Forbidden:
        await ctx.send("❌ Missing permission or role hierarchy to kick this user.")

@bot.command()
@commands.has_permissions(moderate_members=True)
async def timeout(ctx, member: discord.Member, minutes: int = 60, *, reason="Timed out by moderator"):
    if minutes <= 0 or minutes > 40320:
        await ctx.send("❌ Minutes must be between `1` and `40320` (28 days).")
        return
    try:
        until = discord.utils.utcnow() + datetime.timedelta(minutes=minutes)
        await member.timeout(until, reason=f"{reason} | By {ctx.author} (Safi Guard)")
        await ctx.send(f"⏳ **{member}** has been timed out for **`{minutes}` minute(s)**. Reason: `{reason}`")
        await log_event(
            ctx.guild,
            "⏳ Member Timed Out",
            f"**User:** {member.mention} (`{member.id}`)\n**Moderator:** {ctx.author.mention}\n**Duration:** `{minutes} min`\n**Reason:** `{reason}`",
            0xa855f7
        )
    except discord.Forbidden:
        await ctx.send("❌ Missing `Moderate Members` permission or role hierarchy.")

@bot.command()
@commands.has_permissions(manage_channels=True)
async def lockdown(ctx):
    overwrite = ctx.channel.overwrites_for(ctx.guild.default_role)
    overwrite.send_messages = False
    await ctx.channel.set_permissions(ctx.guild.default_role, overwrite=overwrite)
    await ctx.send("🔒 **Channel Locked** by staff. Security mode active.")
    await log_event(ctx.guild, "🔒 Channel Lockdown", f"**Channel:** {ctx.channel.mention}\n**By:** {ctx.author.mention}", 0xf59e0b)

@bot.command()
@commands.has_permissions(manage_channels=True)
async def unlock(ctx):
    overwrite = ctx.channel.overwrites_for(ctx.guild.default_role)
    overwrite.send_messages = None
    await ctx.channel.set_permissions(ctx.guild.default_role, overwrite=overwrite)
    await ctx.send("🔓 **Channel Unlocked.** Normal chat resumed.")
    await log_event(ctx.guild, "🔓 Channel Unlocked", f"**Channel:** {ctx.channel.mention}\n**By:** {ctx.author.mention}", 0x10b981)

@bot.event
async def on_command_error(ctx, error):
    if isinstance(error, commands.MissingPermissions):
        await ctx.send("❌ You don't have permission to use this command.")
    elif isinstance(error, commands.MemberNotFound):
        await ctx.send("❌ Member not found. Mention a valid user like `@user`.")
    elif isinstance(error, commands.BadArgument):
        await ctx.send("❌ Invalid argument. Check command format (e.g., `!timeout @user 60 spam`).")

# ==========================================================
#   6. STARTUP
# ==========================================================
if __name__ == "__main__":
    print("🌐 Starting Keep-Alive Web Server...")
    keep_alive()
    time.sleep(2)

    token = os.getenv("DISCORD_TOKEN", "").strip()
    if not token:
        print("❌ ERROR: DISCORD_TOKEN environment variable missing!")
    else:
        print("🤖 Connecting Safi Guard to Discord...")
        bot.run(token)
