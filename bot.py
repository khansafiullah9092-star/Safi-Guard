import discord
from discord.ext import commands, tasks
from collections import defaultdict
import time
import os
import re
import json
import random
import requests
import datetime
from flask import Flask
from threading import Thread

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
    <title>Safi Guard • AI Shield &amp; Hub</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; font-family: 'Inter', 'Segoe UI', system-ui, sans-serif; }
        body {
            min-height: 100vh;
            background: radial-gradient(circle at 15% 15%, #172554 0%, #090d16 48%, #020617 100%);
            color: #f1f5f9;
            display: flex;
            align-items: center;
            justify-content: center;
            overflow: hidden;
            position: relative;
        }
        .cyber-grid {
            position: fixed;
            inset: -100%;
            width: 300%;
            height: 300%;
            background-image:
                linear-gradient(rgba(56, 189, 248, 0.06) 1px, transparent 1px),
                linear-gradient(90deg, rgba(168, 85, 247, 0.06) 1px, transparent 1px);
            background-size: 48px 48px;
            animation: gridMove 26s linear infinite;
            z-index: 0;
        }
        @keyframes gridMove {
            0% { transform: translate(0, 0); }
            100% { transform: translate(-48px, -48px); }
        }
        .glow-orb {
            position: fixed;
            border-radius: 50%;
            filter: blur(100px);
            opacity: 0.35;
            z-index: 0;
            animation: floatOrb 8s ease-in-out infinite alternate;
        }
        .orb-cyan { width: 300px; height: 300px; background: #06b6d4; top: 6%; left: 10%; }
        .orb-violet { width: 340px; height: 340px; background: #9333ea; bottom: 8%; right: 10%; animation-delay: 2.5s; }
        @keyframes floatOrb {
            0% { transform: translate(0, 0) scale(1); }
            100% { transform: translate(18px, -24px) scale(1.08); }
        }
        .panel {
            position: relative;
            z-index: 2;
            width: 92%;
            max-width: 540px;
            padding: 2.4rem 2rem;
            border-radius: 26px;
            background: rgba(15, 23, 42, 0.62);
            backdrop-filter: blur(20px);
            -webkit-backdrop-filter: blur(20px);
            border: 1px solid rgba(56, 189, 248, 0.28);
            box-shadow: 0 24px 70px rgba(0, 0, 0, 0.65), inset 0 1px 0 rgba(255, 255, 255, 0.08);
            text-align: center;
            overflow: hidden;
        }
        .panel::before {
            content: "";
            position: absolute;
            top: -120%;
            left: -40%;
            width: 180%;
            height: 80px;
            background: linear-gradient(90deg, transparent, rgba(34, 211, 238, 0.14), rgba(192, 132, 252, 0.14), transparent);
            transform: rotate(-12deg);
            animation: scanline 6.5s ease-in-out infinite;
            pointer-events: none;
        }
        @keyframes scanline {
            0% { top: -35%; opacity: 0; }
            30% { opacity: 1; }
            70% { opacity: 1; }
            100% { top: 130%; opacity: 0; }
        }
        .emblem {
            width: 82px;
            height: 82px;
            margin: 0 auto 1.1rem;
            border-radius: 22px;
            display: flex;
            align-items: center;
            justify-content: center;
            background: linear-gradient(135deg, rgba(34, 211, 238, 0.16), rgba(168, 85, 247, 0.16));
            border: 1px solid rgba(34, 211, 238, 0.45);
            box-shadow: 0 0 30px rgba(34, 211, 238, 0.28);
            animation: emblemPulse 3s ease-in-out infinite;
        }
        .emblem span { font-size: 2.5rem; }
        @keyframes emblemPulse {
            0%, 100% { transform: translateY(0) scale(1); box-shadow: 0 0 24px rgba(34, 211, 238, 0.25); }
            50% { transform: translateY(-4px) scale(1.04); box-shadow: 0 0 40px rgba(168, 85, 247, 0.45); }
        }
        .title {
            font-size: 1.9rem;
            font-weight: 800;
            letter-spacing: 1px;
            background: linear-gradient(90deg, #38bdf8, #c084fc, #34d399, #38bdf8);
            background-size: 250% auto;
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            animation: shimmer 6s linear infinite;
        }
        @keyframes shimmer {
            0% { background-position: 0% center; }
            100% { background-position: 250% center; }
        }
        .sub { margin-top: 0.35rem; font-size: 0.9rem; color: #94a3b8; }
        .status-pill {
            display: inline-flex;
            align-items: center;
            gap: 8px;
            margin-top: 1rem;
            padding: 6px 16px;
            border-radius: 999px;
            background: rgba(16, 185, 129, 0.14);
            border: 1px solid rgba(52, 211, 153, 0.4);
            color: #6ee7b7;
            font-size: 0.8rem;
            font-weight: 700;
            letter-spacing: 0.6px;
        }
        .pulse-dot {
            width: 8px;
            height: 8px;
            border-radius: 50%;
            background: #34d399;
            box-shadow: 0 0 12px #34d399;
            animation: dotBeat 1.5s infinite;
        }
        @keyframes dotBeat {
            0%, 100% { transform: scale(1); opacity: 1; }
            50% { transform: scale(1.35); opacity: 0.45; }
        }
        .stats-grid {
            display: grid;
            grid-template-columns: repeat(4, 1fr);
            gap: 10px;
            margin-top: 1.5rem;
        }
        .stat-card {
            background: rgba(2, 6, 23, 0.62);
            border: 1px solid rgba(148, 163, 184, 0.16);
            border-radius: 14px;
            padding: 12px 6px;
            transition: transform 0.2s ease, border-color 0.2s ease;
        }
        .stat-card:hover {
            transform: translateY(-3px);
            border-color: rgba(56, 189, 248, 0.45);
        }
        .stat-label { font-size: 0.65rem; text-transform: uppercase; letter-spacing: 0.7px; color: #94a3b8; }
        .stat-value { margin-top: 5px; font-size: 0.92rem; font-weight: 800; }
        .footer {
            margin-top: 1.6rem;
            padding-top: 1.1rem;
            border-top: 1px solid rgba(148, 163, 184, 0.15);
            font-size: 0.88rem;
            color: #cbd5e1;
        }
        .author {
            color: #38bdf8;
            font-weight: 800;
            text-shadow: 0 0 14px rgba(56, 189, 248, 0.65);
        }
        @media (max-width: 520px) {
            .stats-grid { grid-template-columns: repeat(2, 1fr); }
        }
    </style>
</head>
<body>
    <div class="cyber-grid"></div>
    <div class="glow-orb orb-cyan"></div>
    <div class="glow-orb orb-violet"></div>

    <div class="panel">
        <div class="emblem"><span>🛡️</span></div>
        <div class="title">SAFI GUARD</div>
        <p class="sub">Gemini AI Moderation • Anti-Nuke • Interactive Arcade</p>
        <div class="status-pill"><span class="pulse-dot"></span> SYSTEM ONLINE &amp; ARMED</div>

        <div class="stats-grid">
            <div class="stat-card">
                <div class="stat-label">Anti-Nuke</div>
                <div class="stat-value" style="color:#38bdf8;">3 / 60s</div>
            </div>
            <div class="stat-card">
                <div class="stat-label">Spam Mute</div>
                <div class="stat-value" style="color:#34d399;">1 Hour</div>
            </div>
            <div class="stat-card">
                <div class="stat-label">Gaali Limit</div>
                <div class="stat-value" style="color:#c084fc;">3 Strikes</div>
            </div>
            <div class="stat-card">
                <div class="stat-label">Uptime</div>
                <div class="stat-value" id="uptime" style="color:#fbbf24;">00:00:00</div>
            </div>
        </div>

        <div class="footer">
            Crafted &amp; Engineered by <span class="author">Safi_bluetick</span> ⚡
        </div>
    </div>

    <script>
        const startedAt = Math.floor(Date.now() / 1000);
        function tick() {
            const diff = Math.max(0, Math.floor(Date.now() / 1000) - startedAt);
            const h = String(Math.floor(diff / 3600)).padStart(2, '0');
            const m = String(Math.floor((diff % 3600) / 60)).padStart(2, '0');
            const s = String(diff % 60).padStart(2, '0');
            document.getElementById('uptime').textContent = `${h}:${m}:${s}`;
        }
        setInterval(tick, 1000);
        tick();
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
#   2. GEMINI API CLIENT (MODERATION + !AI COMMAND)
# ==========================================================
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "").strip()
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite").strip()

def call_gemini(prompt: str, system_instruction: str = "", json_mode: bool = False) -> str | None:
    if not GEMINI_API_KEY:
        return None

    url = f"https://generativelanguage.googleapis.com/v1beta/models/{GEMINI_MODEL}:generateContent?key={GEMINI_API_KEY}"
    payload = {
        "contents": [
            {
                "role": "user",
                "parts": [{"text": prompt}]
            }
        ],
        "generationConfig": {
            "temperature": 0.1 if json_mode else 0.7,
            "maxOutputTokens": 120 if json_mode else 500,
        }
    }
    if system_instruction:
        payload["systemInstruction"] = {
            "parts": [{"text": system_instruction}]
        }
    if json_mode:
        payload["generationConfig"]["responseMimeType"] = "application/json"

    try:
        resp = requests.post(url, json=payload, timeout=12)
        if resp.status_code == 200:
            data = resp.json()
            candidates = data.get("candidates", [])
            if candidates:
                parts = candidates[0].get("content", {}).get("parts", [])
                text = "".join(p.get("text", "") for p in parts if "text" in p).strip()
                return text or None
        else:
            print(f"⚠️ Gemini API HTTP {resp.status_code}: {resp.text[:200]}")
    except Exception as e:
        print(f"⚠️ Gemini request error: {e}")
    return None

def gemini_moderate_message(text: str) -> dict:
    """
    Returns dict with action: 'hack_ban' | 'gaali' | 'spam' | 'allow' and reason.
    """
    sys_prompt = (
        "You are Safi Guard's moderation engine for a Discord server. "
        "Analyze the user's message and return strictly JSON with keys 'action' and 'reason'. "
        "Allowed 'action' values:\n"
        "- 'hack_ban': hacking tools, token/cookie loggers, stealers, malware, cheats/exploits, phishing/scam links.\n"
        "- 'gaali': profanity, slurs, abusive insults in English, Roman Urdu, or Hinglish.\n"
        "- 'spam': repetitive spam, message flood, or unsolicited promo spam.\n"
        "- 'allow': normal, safe conversation."
    )
    raw = call_gemini(f"Message to classify:\n{text[:800]}", system_instruction=sys_prompt, json_mode=True)
    if raw:
        try:
            cleaned = re.sub(r"^```(?:json)?\s*|\s*```$", "", raw.strip(), flags=re.IGNORECASE)
            parsed = json.loads(cleaned)
            action = parsed.get("action", "allow")
            if action in {"hack_ban", "gaali", "spam", "allow"}:
                return {
                    "action": action,
                    "reason": str(parsed.get("reason", "Flagged by Gemini AI"))[:200]
                }
        except Exception:
            pass
    return {"action": "allow", "reason": "Fallback"}

# ==========================================================
#   3. DISCORD BOT CONFIGURATION & AUTO-MOD LISTS
# ==========================================================
intents = discord.Intents.default()
intents.members = True
intents.guilds = True
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents, help_command=None)

BAN_LIMIT = 3
TIME_WINDOW = 60

SPAM_LIMIT = 5
SPAM_WINDOW = 6
SPAM_TIMEOUT_SECONDS = 3600  # 1 Hour

GAALI_BAN_STRIKES = 3

env_log_id = os.getenv("LOG_CHANNEL_ID", "0").strip()
LOG_CHANNEL_ID = int(env_log_id) if env_log_id.isdigit() else 0

nuke_tracker = defaultdict(list)
spam_tracker = defaultdict(list)
gaali_strikes = defaultdict(int)

URL_PATTERN = re.compile(r"https?://\S+|www\.\S+", re.IGNORECASE)
HACK_KEYWORDS = [
    "grabber", "token-logger", "tokenlogger", "cookie-logger", "cookielogger",
    "stealer", "infostealer", "rat", "trojan", "keylogger", "malware",
    "exploit", "cracked-cheat", "cheat-loader", "aimbot-crack", "free-nitro-hack",
    "discord-hack", "account-hack", "phish", "phishing", "payload", "backdoor",
    "bypass-2fa", "2fa-bypass", "session-stealer", "roblox-cookie"
]

GAALI_WORDS = [
    "fuck", "bitch", "bastard", "asshole", "dick", "slut", "whore", "idiot",
    "madarchod", "bhenchod", "bhosdike", "chutiya", "bc", "mc", "bsdk",
    "harami", "kutta", "kutti", "gandu", "randi", "laudu", "lund", "gaand"
]

PRESENCES = [
    discord.Activity(type=discord.ActivityType.watching, name="🛡️ Safi Guard AI | 24/7"),
    discord.Activity(type=discord.ActivityType.listening, name="⚡ !ai • !ttt • 3 Ban = Auto-Ban"),
    discord.Activity(type=discord.ActivityType.playing, name="💻 Made by Safi_bluetick"),
]

@tasks.loop(seconds=10)
async def cycle_presence():
    activity = PRESENCES[cycle_presence.current_loop % len(PRESENCES)]
    await bot.change_presence(activity=activity, status=discord.Status.online)

@bot.event
async def on_ready():
    print("==============================================")
    print("   🛡️ SAFI GUARD AI IS NOW ONLINE")
    print(f"   🤖 Bot Account : {bot.user}")
    print(f"   🧠 Gemini Model: {GEMINI_MODEL if GEMINI_API_KEY else 'Not Configured (Rule Fallback)'}")
    print("   ⚡ Developer   : Safi_bluetick")
    print("==============================================")
    if not cycle_presence.is_running():
        cycle_presence.start()

async def log_event(guild, title, desc, color=0x38bdf8):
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
    if not URL_PATTERN.search(lower):
        return False
    return any(word in lower for word in HACK_KEYWORDS)

def contains_gaali(text: str) -> bool:
    cleaned = re.sub(r"[^a-zA-Z0-9\s]", " ", text.lower())
    tokens = set(cleaned.split())
    if any(word in tokens for word in GAALI_WORDS):
        return True
    compact = re.sub(r"[^a-zA-Z0-9]", "", text.lower())
    return any(w in compact for w in ["madarchod", "bhenchod", "bhosdike", "chutiya", "asshole", "bastard", "motherfucker"])

# ==========================================================
#   4. ANTI-NUKE & SMART AI AUTO-MODERATION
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
                f"{actor.mention} crossed `{BAN_LIMIT}` {action_type}s, but I lack role hierarchy to ban them!",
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

async def apply_gaali_strike(message, member, reason="Abusive language"):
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
            f"**Reason:** `{reason}`",
            color=0xf59e0b
        )
    else:
        try:
            await message.guild.ban(
                member,
                reason=f"Auto-Mod: Reached {GAALI_BAN_STRIKES} gaali strikes ({reason}) | Safi Guard"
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
                f"{member.mention} reached `{GAALI_BAN_STRIKES}` gaali strikes, but I lack role hierarchy to ban them.",
                color=0xf59e0b
            )

async def apply_hack_ban(message, member, reason="Hacking/malicious link"):
    try:
        await message.delete()
    except discord.Forbidden:
        pass
    try:
        await message.guild.ban(
            member,
            reason=f"Auto-Mod: {reason} | Safi Guard by Safi_bluetick"
        )
        await message.channel.send(
            f"🔨 {member.mention} was **banned** for sending a hacking/suspicious link."
        )
        await log_event(
            message.guild,
            "🏴‍☠️ HACKING LINK AUTO-BAN",
            f"**User:** {member.mention} (`{member.id}`)\n"
            f"**Channel:** {message.channel.mention}\n"
            f"**Reason:** `{reason}`",
            color=0xef4444
        )
    except discord.Forbidden:
        await log_event(
            message.guild,
            "⚠️ MISSING BAN PERMISSION",
            f"Hacking link from {member.mention} detected, but I lack role hierarchy to ban them.",
            color=0xf59e0b
        )

async def apply_spam_timeout(message, member, reason="Spamming"):
    try:
        await message.delete()
    except discord.Forbidden:
        pass
    try:
        until = discord.utils.utcnow() + datetime.timedelta(seconds=SPAM_TIMEOUT_SECONDS)
        await member.timeout(until, reason=f"Auto-Mod: {reason} (1 Hour Timeout) | Safi Guard")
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
            f"Spam from {member.mention} detected, but I lack `Moderate Members` permission or role hierarchy.",
            color=0xf59e0b
        )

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

    if not is_privileged and not message.content.lower().startswith("!ai"):
        content = message.content or ""

        # Fast local rule checks first
        if contains_hacking_link(content):
            await apply_hack_ban(message, member, "Suspicious/hacking link keyword")
            return

        if contains_gaali(content):
            await apply_gaali_strike(message, member, "Profanity / abusive language")
            return

        now = time.time()
        uid = member.id
        spam_tracker[uid] = [t for t in spam_tracker[uid] if now - t < SPAM_WINDOW]
        spam_tracker[uid].append(now)

        if len(spam_tracker[uid]) >= SPAM_LIMIT:
            spam_tracker[uid].clear()
            await apply_spam_timeout(message, member, "Message flood / spam")
            return

        # Gemini AI semantic check for links or longer messages
        if GEMINI_API_KEY and (URL_PATTERN.search(content) or len(content) >= 12):
            verdict = gemini_moderate_message(content)
            action = verdict["action"]
            reason = verdict["reason"]
            if action == "hack_ban":
                await apply_hack_ban(message, member, reason)
                return
            elif action == "gaali":
                await apply_gaali_strike(message, member, reason)
                return
            elif action == "spam":
                await apply_spam_timeout(message, member, reason)
                return

    await bot.process_commands(message)

# ==========================================================
#   5. INTERACTIVE TIC-TAC-TOE GAME (!ttt)
# ==========================================================
WIN_COMBOS = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),
    (0, 3, 6), (1, 4, 7), (2, 5, 8),
    (0, 4, 8), (2, 4, 6),
]

def check_ttt_winner(board):
    for a, b, c in WIN_COMBOS:
        if board[a] != " " and board[a] == board[b] == board[c]:
            return board[a]
    if " " not in board:
        return "DRAW"
    return None

class TTTButton(discord.ui.Button):
    def __init__(self, idx: int):
        super().__init__(style=discord.ButtonStyle.secondary, label="\u200b", row=idx // 3)
        self.idx = idx

    async def callback(self, interaction: discord.Interaction):
        view: TicTacToeView = self.view
        current_player = view.player_x if view.turn == "X" else view.player_o

        if current_player is None:
            if interaction.user.id != view.player_x.id:
                await interaction.response.send_message("❌ This is not your solo match!", ephemeral=True)
                return
        elif interaction.user.id != current_player.id:
            await interaction.response.send_message("❌ It's not your turn right now!", ephemeral=True)
            return

        if view.board[self.idx] != " ":
            await interaction.response.send_message("❌ Spot already taken!", ephemeral=True)
            return

        view.board[self.idx] = view.turn
        self.label = "❌" if view.turn == "X" else "⭕"
        self.style = discord.ButtonStyle.danger if view.turn == "X" else discord.ButtonStyle.primary
        self.disabled = True

        result = check_ttt_winner(view.board)
        if result:
            for item in view.children:
                item.disabled = True
            view.stop()
            if result == "DRAW":
                status_text = "🤝 **Match Drawn!** Well played!"
            elif result == "X":
                status_text = f"🏆 **{view.player_x.mention} (`❌`) wins the game!**"
            else:
                winner_mention = view.player_o.mention if view.player_o else "**Safi Guard AI (`⭕`)**"
                status_text = f"🏆 {winner_mention} wins the game!"
            await interaction.response.edit_message(content=status_text, view=view)
            return

        # Switch turn
        view.turn = "O" if view.turn == "X" else "X"

        # If solo mode and it's bot's turn (O)
        if view.player_o is None and view.turn == "O":
            empty_spots = [i for i, cell in enumerate(view.board) if cell == " "]
            if empty_spots:
                bot_choice = random.choice(empty_spots)
                view.board[bot_choice] = "O"
                bot_btn = view.children[bot_choice]
                bot_btn.label = "⭕"
                bot_btn.style = discord.ButtonStyle.primary
                bot_btn.disabled = True

                bot_res = check_ttt_winner(view.board)
                if bot_res:
                    for item in view.children:
                        item.disabled = True
                    view.stop()
                    if bot_res == "DRAW":
                        status_text = "🤝 **Match Drawn!**"
                    else:
                        status_text = "🤖 **Safi Guard AI (`⭕`) wins!** Try again with `!ttt`."
                    await interaction.response.edit_message(content=status_text, view=view)
                    return

            view.turn = "X"

        next_player = view.player_x.mention if view.turn == "X" else (view.player_o.mention if view.player_o else "Safi Guard AI")
        symbol = "❌" if view.turn == "X" else "⭕"
        await interaction.response.edit_message(
            content=f"🎮 **Tic-Tac-Toe** • Turn: {next_player} (`{symbol}`)",
            view=view
        )

class TicTacToeView(discord.ui.View):
    def __init__(self, player_x: discord.Member, player_o: discord.Member | None):
        super().__init__(timeout=180)
        self.player_x = player_x
        self.player_o = player_o
        self.turn = "X"
        self.board = [" "] * 9
        for i in range(9):
            self.add_item(TTTButton(i))

@bot.command(aliases=["tictactoe", "xo"])
async def ttt(ctx, opponent: discord.Member = None):
    if opponent and opponent.bot:
        await ctx.send("❌ You cannot challenge another bot! Use `!ttt` for AI mode or `!ttt @player`.")
        return
    if opponent and opponent.id == ctx.author.id:
        await ctx.send("❌ You cannot play against yourself! Mention a friend or use `!ttt`.")
        return

    view = TicTacToeView(ctx.author, opponent)
    if opponent:
        msg = f"🎮 **Tic-Tac-Toe Started!** {ctx.author.mention} (`❌`) vs {opponent.mention} (`⭕`)\nTurn: {ctx.author.mention} (`❌`)"
    else:
        msg = f"🎮 **Solo Tic-Tac-Toe Started!** {ctx.author.mention} (`❌`) vs **Safi Guard AI** (`⭕`)\nTurn: {ctx.author.mention} (`❌`)"
    await ctx.send(msg, view=view)

# ==========================================================
#   6. MODERATION, !CLEAR, !AI & INFO COMMANDS
# ==========================================================
@bot.command(name="ai")
async def ai_ask(ctx, *, question: str = None):
    if not question:
        await ctx.send("❌ Sawal likho! Example: `!Ai who is elon musk`")
        return
    if not GEMINI_API_KEY:
        await ctx.send("❌ `GEMINI_API_KEY` environment variable set nahi hai.")
        return

    async with ctx.typing():
        sys_inst = (
            "You are Safi Guard AI inside a Discord server built by Safi_bluetick. "
            "Give clear, helpful, concise answers that fit nicely in a Discord embed (under 1800 characters)."
        )
        answer = call_gemini(question, system_instruction=sys_inst, json_mode=False)

    if not answer:
        await ctx.send("⚠️ Gemini AI se response nahi mil saka. Thori der baad dobara try karo.")
        return

    if len(answer) > 1900:
        answer = answer[:1900] + "..."

    embed = discord.Embed(
        title="🧠 Safi Guard • Gemini AI",
        color=0x38bdf8,
        timestamp=datetime.datetime.now(datetime.timezone.utc)
    )
    embed.add_field(name="❓ Question", value=question[:500], inline=False)
    embed.add_field(name="💡 Answer", value=answer, inline=False)
    embed.set_footer(text=f"Asked by {ctx.author} • Powered by Gemini & Safi_bluetick")
    await ctx.send(embed=embed)

@bot.command()
@commands.has_permissions(manage_messages=True)
async def clear(ctx, *args):
    """
    Staff-only message purge command.
    Supports: !clear 12  OR  !clear amount 12
    """
    if not args:
        await ctx.send("❌ Count batao! Example: `!clear 12`", delete_after=6)
        return

    amount = None
    for token in args:
        if token.isdigit():
            amount = int(token)
            break

    if amount is None or amount < 1 or amount > 100:
        await ctx.send("❌ Please enter a valid number between `1` and `100` (e.g., `!clear 12`).", delete_after=6)
        return

    try:
        await ctx.message.delete()
    except (discord.Forbidden, discord.HTTPException):
        pass

    deleted = await ctx.channel.purge(limit=amount)
    confirm_msg = await ctx.send(f"🧹 Deleted **`{len(deleted)}`** message(s) by {ctx.author.mention}.", delete_after=5)
    await log_event(
        ctx.guild,
        "🧹 Messages Cleared",
        f"**Channel:** {ctx.channel.mention}\n**Staff:** {ctx.author.mention}\n**Deleted:** `{len(deleted)}` messages",
        color=0x38bdf8
    )

@bot.command(aliases=["info", "security", "help"])
async def about(ctx):
    uptime_sec = int(time.time() - START_TIME)
    hours, rem = divmod(uptime_sec, 3600)
    minutes, seconds = divmod(rem, 60)

    embed = discord.Embed(
        title="🛡️ Safi Guard • AI Security & Utility Bot",
        description="24/7 Gemini AI moderation, anti-nuke protection, staff tools, and interactive games.",
        color=0x38bdf8,
        timestamp=datetime.datetime.now(datetime.timezone.utc)
    )
    embed.add_field(name="🚨 Anti-Nuke", value=f"`{BAN_LIMIT}` Bans/Kicks in `{TIME_WINDOW}s` = **Auto-Ban**", inline=False)
    embed.add_field(name="⚠️ Gaali Rule", value="Warn #1 → Warn #2 → **Ban on #3**", inline=True)
    embed.add_field(name="⏳ Spam Rule", value="**1 Hour Timeout**", inline=True)
    embed.add_field(name="🏴‍☠️ Hack Links", value="**Instant Auto-Ban**", inline=True)
    embed.add_field(name="🛠️ Staff Cmds", value="`!ban`, `!kick`, `!timeout`, `!clear <n>`, `!lockdown`, `!unlock`", inline=False)
    embed.add_field(name="🎮 Fun & AI", value="`!ai <question>`, `!ttt [@user]`", inline=False)
    embed.add_field(name="⏱️ Uptime & Ping", value=f"`{hours}h {minutes}m {seconds}s` • `{round(bot.latency * 1000)}ms`", inline=True)
    embed.add_field(name="👨‍💻 Created By", value="**Safi_bluetick**", inline=True)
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
        await ctx.send("❌ Sirf staff members is command ko use kar sakte hain.")
    elif isinstance(error, commands.MemberNotFound):
        await ctx.send("❌ Member nahi mila. Valid `@user` mention karo.")
    elif isinstance(error, commands.BadArgument):
        await ctx.send("❌ Ghalat input. Command format check karo.")

# ==========================================================
#   7. STARTUP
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
