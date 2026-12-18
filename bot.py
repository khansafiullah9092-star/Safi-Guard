import discord
from discord.ext import commands, tasks
from collections import defaultdict
import time
import os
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
    <title>Safi_bluetick • Anti-Nuke Sentinel</title>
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
        /* Animated Cyber Grid */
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
        /* Ambient Glow Orbs */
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
        /* Glass Card */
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
        .subtitle {
            margin-top: 0.4rem;
            font-size: 0.9rem;
            color: #94a3b8;
        }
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
        <h1>SENTINEL GUARD v2.0</h1>
        <p class="subtitle">24/7 Automated Anti-Nuke &amp; Moderation Shield</p>
        <div class="badge"><span class="dot"></span> ONLINE &amp; MONITORING</div>

        <div class="grid-stats">
            <div class="box">
                <div class="box-title">Nuke Threshold</div>
                <div class="box-val" style="color:#22d3ee;">3 / 60s</div>
            </div>
            <div class="box">
                <div class="box-title">Uptime</div>
                <div class="box-val" id="uptime" style="color:#34d399;">00:00:00</div>
            </div>
            <div class="box">
                <div class="box-title">Status</div>
                <div class="box-val" style="color:#c084fc;">ARMED</div>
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
    app.run(host='0.0.0.0', port=port)

def keep_alive():
    t = Thread(target=run_web, daemon=True)
    t.start()

# ==========================================================
#   2. DISCORD BOT CONFIGURATION
# ==========================================================
intents = discord.Intents.default()
intents.members = True
intents.guilds = True
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents, help_command=None)

# Security Settings
BAN_LIMIT = 3          # 3 bans or kicks triggers auto-ban
TIME_WINDOW = 60       # Within 60 seconds
SPAM_LIMIT = 6         # 6 messages in 6 seconds = warning
SPAM_WINDOW = 6

# Log Channel ID: Render Env Var LOG_CHANNEL_ID se le sakta hai ya yahan directly daalo
env_log_id = os.getenv("LOG_CHANNEL_ID", "0")
LOG_CHANNEL_ID = int(env_log_id) if env_log_id.isdigit() else 0

nuke_tracker = defaultdict(list)
spam_tracker = defaultdict(list)

PRESENCES = [
    discord.Activity(type=discord.ActivityType.watching, name="🛡️ Server Security | 24/7"),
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
    print("   🛡️ SENTINEL GUARD v2.0 IS NOW ONLINE")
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
        embed.set_footer(text="⚡ Sentinel Guard • Developed by Safi_bluetick")
        await ch.send(embed=embed)

# ==========================================================
#   3. ANTI-NUKE & ANTI-SPAM ENGINE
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
                f"{actor.mention} crossed `{BAN_LIMIT}` {action_type}s, but I lack role hierarchy to ban them.\n"
                f"**Fix:** Move **Sentinel Guard** role above moderator roles.",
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

@bot.event
async def on_message(message):
    if message.author.bot or not message.guild:
        return

    # Basic spam check (ignored for admins)
    if not message.author.guild_permissions.administrator:
        now = time.time()
        uid = message.author.id
        spam_tracker[uid] = [t for t in spam_tracker[uid] if now - t < SPAM_WINDOW]
        spam_tracker[uid].append(now)

        if len(spam_tracker[uid]) >= SPAM_LIMIT:
            spam_tracker[uid].clear()
            try:
                await message.delete()
                warn = await message.channel.send(
                    f"⚠️ {message.author.mention}, slow down! Spamming is not allowed.",
                    delete_after=5
                )
            except discord.Forbidden:
                pass

    await bot.process_commands(message)

# ==========================================================
#   4. COMMANDS (!about, !lockdown, !unlock)
# ==========================================================
@bot.command(aliases=["info", "security", "help"])
async def about(ctx):
    uptime_sec = int(time.time() - START_TIME)
    hours, rem = divmod(uptime_sec, 3600)
    minutes, seconds = divmod(rem, 60)

    embed = discord.Embed(
        title="🛡️ Sentinel Guard v2.0 • Security Overview",
        description="Automated anti-nuke, anti-spam, and emergency channel control system.",
        color=0x22d3ee,
        timestamp=datetime.datetime.now(datetime.timezone.utc)
    )
    embed.add_field(name="🚨 Anti-Nuke Policy", value=f"`{BAN_LIMIT}` Bans/Kicks in `{TIME_WINDOW}s` = **Auto-Ban**", inline=False)
    embed.add_field(name="⏱️ Uptime", value=f"`{hours}h {minutes}m {seconds}s`", inline=True)
    embed.add_field(name="🏓 Latency", value=f"`{round(bot.latency * 1000)}ms`", inline=True)
    embed.add_field(name="🛠️ Commands", value="`!about`, `!lockdown`, `!unlock`", inline=True)
    embed.add_field(name="👨‍💻 Created By", value="**Safi_bluetick**", inline=False)
    embed.set_footer(text="⚡ Engineered & Designed by Safi_bluetick")
    await ctx.send(embed=embed)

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

# ==========================================================
#   5. STARTUP
# ==========================================================
if __name__ == "__main__":
    keep_alive()
    token = os.getenv("DISCORD_TOKEN")
    if not token:
        print("❌ ERROR: DISCORD_TOKEN environment variable missing!")
    else:
        bot.run(token)
