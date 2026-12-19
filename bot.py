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
    <title>Safi Guard • AI Shield &amp; Level Engine</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; font-family: 'Inter', 'Segoe UI', system-ui, sans-serif; }
        body {
            min-height: 100vh;
            background: radial-gradient(circle at 15% 15%, #0f172a 0%, #070b14 55%, #02040a 100%);
            color: #f8fafc;
            display: flex;
            align-items: center;
            justify-content: center;
            overflow: hidden;
            position: relative;
        }
        .matrix-grid {
            position: fixed;
            inset: -100%;
            width: 300%;
            height: 300%;
            background-image:
                linear-gradient(rgba(34, 211, 238, 0.06) 1px, transparent 1px),
                linear-gradient(90deg, rgba(168, 85, 247, 0.06) 1px, transparent 1px);
            background-size: 46px 46px;
            animation: gridDrift 28s linear infinite;
            z-index: 0;
        }
        @keyframes gridDrift {
            0% { transform: translate(0, 0); }
            100% { transform: translate(-46px, -46px); }
        }
        .aurora {
            position: fixed;
            border-radius: 50%;
            filter: blur(110px);
            opacity: 0.36;
            z-index: 0;
            animation: auroraMove 9s ease-in-out infinite alternate;
        }
        .aurora-1 { width: 320px; height: 320px; background: #06b6d4; top: 5%; left: 8%; }
        .aurora-2 { width: 360px; height: 360px; background: #a855f7; bottom: 6%; right: 8%; animation-delay: 2s; }
        .aurora-3 { width: 240px; height: 240px; background: #10b981; top: 55%; left: 45%; animation-delay: 4s; }
        @keyframes auroraMove {
            0% { transform: translate(0, 0) scale(1); }
            100% { transform: translate(22px, -28px) scale(1.1); }
        }
        .card {
            position: relative;
            z-index: 2;
            width: 92%;
            max-width: 560px;
            padding: 2.5rem 2rem;
            border-radius: 28px;
            background: rgba(15, 23, 42, 0.64);
            backdrop-filter: blur(22px);
            -webkit-backdrop-filter: blur(22px);
            border: 1px solid rgba(34, 211, 238, 0.32);
            box-shadow: 0 25px 80px rgba(0, 0, 0, 0.7), 0 0 40px rgba(34, 211, 238, 0.14);
            text-align: center;
            overflow: hidden;
        }
        .scan-beam {
            position: absolute;
            left: -20%;
            width: 140%;
            height: 70px;
            background: linear-gradient(180deg, transparent, rgba(34, 211, 238, 0.14), rgba(168, 85, 247, 0.12), transparent);
            animation: scanMove 5.5s linear infinite;
            pointer-events: none;
        }
        @keyframes scanMove {
            0% { top: -25%; }
            100% { top: 120%; }
        }
        .core-ring {
            width: 88px;
            height: 88px;
            margin: 0 auto 1.1rem;
            border-radius: 24px;
            display: flex;
            align-items: center;
            justify-content: center;
            background: linear-gradient(135deg, rgba(34, 211, 238, 0.18), rgba(168, 85, 247, 0.18));
            border: 1px solid rgba(34, 211, 238, 0.5);
            box-shadow: 0 0 32px rgba(34, 211, 238, 0.35);
            animation: coreFloat 3.2s ease-in-out infinite;
        }
        .core-ring span { font-size: 2.6rem; }
        @keyframes coreFloat {
            0%, 100% { transform: translateY(0) rotate(0deg); }
            50% { transform: translateY(-5px) rotate(2deg); }
        }
        .brand-title {
            font-size: 2rem;
            font-weight: 900;
            letter-spacing: 1.5px;
            background: linear-gradient(90deg, #22d3ee, #c084fc, #34d399, #22d3ee);
            background-size: 250% auto;
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            animation: textFlow 5.5s linear infinite;
        }
        @keyframes textFlow {
            0% { background-position: 0% center; }
            100% { background-position: 250% center; }
        }
        .tagline { margin-top: 0.35rem; font-size: 0.9rem; color: #94a3b8; }
        .live-badge {
            display: inline-flex;
            align-items: center;
            gap: 8px;
            margin-top: 1rem;
            padding: 6px 16px;
            border-radius: 999px;
            background: rgba(16, 185, 129, 0.15);
            border: 1px solid rgba(52, 211, 153, 0.45);
            color: #6ee7b7;
            font-size: 0.8rem;
            font-weight: 700;
            letter-spacing: 0.6px;
        }
        .live-dot {
            width: 8px;
            height: 8px;
            border-radius: 50%;
            background: #34d399;
            box-shadow: 0 0 12px #34d399;
            animation: pulseDot 1.4s infinite;
        }
        @keyframes pulseDot {
            0%, 100% { transform: scale(1); opacity: 1; }
            50% { transform: scale(1.4); opacity: 0.4; }
        }
        .metrics {
            display: grid;
            grid-template-columns: repeat(4, 1fr);
            gap: 10px;
            margin-top: 1.5rem;
        }
        .metric {
            background: rgba(2, 6, 23, 0.65);
            border: 1px solid rgba(148, 163, 184, 0.16);
            border-radius: 15px;
            padding: 12px 6px;
            transition: transform 0.2s ease, border-color 0.2s ease;
        }
        .metric:hover {
            transform: translateY(-3px);
            border-color: rgba(34, 211, 238, 0.45);
        }
        .m-label { font-size: 0.65rem; text-transform: uppercase; letter-spacing: 0.7px; color: #94a3b8; }
        .m-val { margin-top: 5px; font-size: 0.92rem; font-weight: 800; }
        .footer {
            margin-top: 1.6rem;
            padding-top: 1.1rem;
            border-top: 1px solid rgba(148, 163, 184, 0.15);
            font-size: 0.88rem;
            color: #cbd5e1;
        }
        .creator {
            color: #22d3ee;
            font-weight: 800;
            text-shadow: 0 0 14px rgba(34, 211, 238, 0.65);
        }
        @media (max-width: 520px) {
            .metrics { grid-template-columns: repeat(2, 1fr); }
        }
    </style>
</head>
<body>
    <div class="matrix-grid"></div>
    <div class="aurora aurora-1"></div>
    <div class="aurora aurora-2"></div>
    <div class="aurora aurora-3"></div>

    <div class="card">
        <div class="scan-beam"></div>
        <div class="core-ring"><span>🛡️</span></div>
        <div class="brand-title">SAFI GUARD</div>
        <p class="tagline">Anti-Nuke • Gemini AI • 2H Hard Trivia Levels</p>
        <div class="live-badge"><span class="live-dot"></span> ACTIVE &amp; GUARDING</div>

        <div class="metrics">
            <div class="metric">
                <div class="m-label">Anti-Nuke</div>
                <div class="m-val" style="color:#22d3ee;">3 / 60s</div>
            </div>
            <div class="metric">
                <div class="m-label">Spam Mute</div>
                <div class="m-val" style="color:#34d399;">1 Hour</div>
            </div>
            <div class="metric">
                <div class="m-label">Gaali Limit</div>
                <div class="m-val" style="color:#c084fc;">3 Strikes</div>
            </div>
            <div class="metric">
                <div class="m-label">Uptime</div>
                <div class="m-val" id="uptime" style="color:#fbbf24;">00:00:00</div>
            </div>
        </div>

        <div class="footer">
            Engineered with precision by <span class="creator">Safi_bluetick</span> ⚡
        </div>
    </div>

    <script>
        const t0 = Math.floor(Date.now() / 1000);
        function updateTimer() {
            const sec = Math.max(0, Math.floor(Date.now() / 1000) - t0);
            const h = String(Math.floor(sec / 3600)).padStart(2, '0');
            const m = String(Math.floor((sec % 3600) / 60)).padStart(2, '0');
            const s = String(sec % 60).padStart(2, '0');
            document.getElementById('uptime').textContent = `${h}:${m}:${s}`;
        }
        setInterval(updateTimer, 1000);
        updateTimer();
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
#   2. GEMINI API CLIENT (PER-GUILD KEY VIA !api)
# ==========================================================
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-2.5-flash").strip()
guild_gemini_keys: dict[int, str] = {}  # {guild_id: api_key}

def get_guild_api_key(guild_id: int | None) -> str:
    if guild_id and guild_id in guild_gemini_keys and guild_gemini_keys[guild_id]:
        return guild_gemini_keys[guild_id]
    return os.getenv("GEMINI_API_KEY", "").strip()

def call_gemini(prompt: str, system_instruction: str = "", json_mode: bool = False, guild_id: int | None = None) -> str | None:
    api_key = get_guild_api_key(guild_id)
    if not api_key:
        return None

    url = f"https://generativelanguage.googleapis.com/v1beta/models/{GEMINI_MODEL}:generateContent?key={api_key}"
    payload = {
        "contents": [
            {
                "role": "user",
                "parts": [{"text": prompt}]
            }
        ],
        "generationConfig": {
            "temperature": 0.15 if json_mode else 0.7,
            "maxOutputTokens": 220 if json_mode else 600,
        }
    }
    if system_instruction:
        payload["systemInstruction"] = {
            "parts": [{"text": system_instruction}]
        }
    if json_mode:
        payload["generationConfig"]["responseMimeType"] = "application/json"

    try:
        resp = requests.post(url, json=payload, timeout=14)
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

def gemini_moderate_message(text: str, guild_id: int) -> dict:
    sys_prompt = (
        "You are Safi Guard's moderation engine for a Discord server. "
        "Analyze the user's message and return strictly JSON with keys 'action' and 'reason'. "
        "Allowed 'action' values:\n"
        "- 'hack_ban': hacking tools, token/cookie loggers, stealers, malware, cheats/exploits, phishing/scam links.\n"
        "- 'gaali': profanity, slurs, abusive insults in English, Roman Urdu, or Hinglish.\n"
        "- 'spam': repetitive spam, message flood, or unsolicited promo spam.\n"
        "- 'allow': normal, safe conversation."
    )
    raw = call_gemini(f"Message to classify:\n{text[:800]}", system_instruction=sys_prompt, json_mode=True, guild_id=guild_id)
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
#   3. DISCORD BOT CONFIGURATION & STATE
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
QUESTION_INTERVAL_SECONDS = 7200  # 2 Hours

env_log_id = os.getenv("LOG_CHANNEL_ID", "0").strip()
DEFAULT_LOG_CHANNEL_ID = int(env_log_id) if env_log_id.isdigit() else 0

# Per-guild configurations & trackers
security_log_channels: dict[int, int] = {}   # {guild_id: channel_id}
lvlup_channels: dict[int, int] = {}          # {guild_id: channel_id}
question_channels: set[int] = set()          # set of channel_ids where !question_bot was activated
active_questions: dict[int, dict] = {}       # {channel_id: {"question": str, "answer_hint": str, "solved": bool}}
user_levels: dict[tuple[int, int], int] = defaultdict(lambda: 1)  # {(guild_id, user_id): level}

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

FALLBACK_HARD_QUESTIONS = [
    ("Which sorting algorithm has an average and worst-case time complexity of O(n log n) and sorts in-place with O(log n) stack space?", "heapsort"),
    ("In cryptography, which asymmetric algorithm relies on the hardness of the Elliptic Curve Discrete Logarithm Problem?", "ecdsa"),
    ("What HTTP status code represents 'Too Many Requests' used for rate limiting?", "429"),
    ("Which data structure enables amortized O(1) push/pop and FIFO ordering using two stacks?", "queue"),
    ("In networking, what layer of the OSI model handles routing and logical addressing (IP)?", "network"),
]

PRESENCES = [
    discord.Activity(type=discord.ActivityType.watching, name="🛡️ Safi Guard AI | 24/7"),
    discord.Activity(type=discord.ActivityType.listening, name="⚡ !api • !security • !lvlup • !ttt"),
    discord.Activity(type=discord.ActivityType.playing, name="💻 Crafted by Safi_bluetick"),
]

def get_security_channel(guild: discord.Guild):
    if not guild:
        return None
    cid = security_log_channels.get(guild.id, DEFAULT_LOG_CHANNEL_ID)
    return guild.get_channel(cid) if cid else None

async def log_event(guild: discord.Guild, title: str, desc: str, color: int = 0x22d3ee):
    ch = get_security_channel(guild)
    if ch:
        embed = discord.Embed(
            title=title,
            description=desc,
            color=color,
            timestamp=datetime.datetime.now(datetime.timezone.utc)
        )
        embed.set_footer(text="⚡ Safi Guard Security Logs • Built by Safi_bluetick")
        try:
            await ch.send(embed=embed)
        except discord.Forbidden:
            pass

async def send_levelup_notification(guild: discord.Guild, member: discord.Member, new_level: int, fallback_channel=None):
    target_ch = None
    if guild and guild.id in lvlup_channels:
        target_ch = guild.get_channel(lvlup_channels[guild.id])
    if not target_ch:
        target_ch = fallback_channel

    if target_ch:
        embed = discord.Embed(
            title="🎉 PROFILE LEVEL UP!",
            description=f"{member.mention} answered the hard question correctly and leveled up!",
            color=0x34d399,
            timestamp=datetime.datetime.now(datetime.timezone.utc)
        )
        embed.add_field(name="👤 Player", value=member.mention, inline=True)
        embed.add_field(name="⭐ New Level", value=f"**Level {new_level}**", inline=True)
        embed.set_footer(text="⚡ Safi Guard Level System • Built by Safi_bluetick")
        try:
            await target_ch.send(embed=embed)
        except discord.Forbidden:
            pass

async def post_hard_question(channel: discord.TextChannel):
    guild_id = channel.guild.id if channel.guild else None
    q_text = None
    ans_text = None

    if get_guild_api_key(guild_id):
        prompt = (
            "Generate ONE difficult technical, math, logic, or computer science trivia question. "
            "Return strictly JSON with keys 'question' and 'answer' (short concise answer)."
        )
        raw = call_gemini(prompt, system_instruction="You are a hard trivia question generator.", json_mode=True, guild_id=guild_id)
        if raw:
            try:
                cleaned = re.sub(r"^```(?:json)?\s*|\s*```$", "", raw.strip(), flags=re.IGNORECASE)
                parsed = json.loads(cleaned)
                q_text = str(parsed.get("question", "")).strip()
                ans_text = str(parsed.get("answer", "")).strip().lower()
            except Exception:
                pass

    if not q_text or not ans_text:
        q_text, ans_text = random.choice(FALLBACK_HARD_QUESTIONS)

    active_questions[channel.id] = {
        "question": q_text,
        "answer": ans_text,
        "solved": False
    }

    embed = discord.Embed(
        title="🧠 SAFI GUARD • 2-HOUR HARD CHALLENGE",
        description=f"**{q_text}**\n\n*First person to reply with the right answer levels up their profile!* (+1 Level)",
        color=0xc084fc,
        timestamp=datetime.datetime.now(datetime.timezone.utc)
    )
    embed.add_field(name="⏱️ Interval", value="Every 2 Hours", inline=True)
    embed.add_field(name="🏆 Reward", value="+1 Profile Level", inline=True)
    embed.set_footer(text="⚡ Safi Guard Challenge • Built by Safi_bluetick")
    await channel.send(embed=embed)

@tasks.loop(seconds=10)
async def cycle_presence():
    activity = PRESENCES[cycle_presence.current_loop % len(PRESENCES)]
    await bot.change_presence(activity=activity, status=discord.Status.online)

@tasks.loop(seconds=QUESTION_INTERVAL_SECONDS)
async def scheduled_hard_questions():
    for ch_id in list(question_channels):
        ch = bot.get_channel(ch_id)
        if isinstance(ch, discord.TextChannel):
            try:
                await post_hard_question(ch)
            except discord.Forbidden:
                pass

@scheduled_hard_questions.before_loop
async def before_questions():
    await bot.wait_until_ready()

@bot.event
async def on_ready():
    print("==============================================")
    print("   🛡️ SAFI GUARD AI IS NOW ONLINE")
    print(f"   🤖 Bot Account : {bot.user}")
    print("   ⚡ Developer   : Safi_bluetick")
    print("==============================================")
    if not cycle_presence.is_running():
        cycle_presence.start()
    if not scheduled_hard_questions.is_running():
        scheduled_hard_questions.start()

# ==========================================================
#   4. MODERATION & TIMEOUT HELPER (ROLE HIERARCHY FIX)
# ==========================================================
def can_bot_moderate_member(guild: discord.Guild, target: discord.Member) -> tuple[bool, str]:
    me = guild.me
    if not me:
        return False, "Bot member context unavailable."
    if target.id == guild.owner_id:
        return False, "Cannot moderate the server owner."
    if target.id == me.id:
        return False, "Cannot moderate myself."
    if me.top_role <= target.top_role:
        return False, (
            f"Role hierarchy issue: move **SAFI GUARD** role above **{target.top_role.name}** "
            f"in *Server Settings → Roles*."
        )
    return True, "OK"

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
            f"**User:** {member.mention} (`{member.id}`)\n**Channel:** {message.channel.mention}\n**Reason:** `{reason}`",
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
                f"**User:** {member.mention} (`{member.id}`)\n**Channel:** {message.channel.mention}\n**Action:** `BANNED AFTER 3 WARNINGS`",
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
            f"**User:** {member.mention} (`{member.id}`)\n**Channel:** {message.channel.mention}\n**Reason:** `{reason}`",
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
    ok, diag = can_bot_moderate_member(message.guild, member)
    if not ok:
        await log_event(message.guild, "⚠️ AUTO-TIMEOUT SKIPPED", f"{member.mention}: {diag}", color=0xf59e0b)
        return
    try:
        until = discord.utils.utcnow() + datetime.timedelta(seconds=SPAM_TIMEOUT_SECONDS)
        await member.timeout(until, reason=f"Auto-Mod: {reason} (1 Hour Timeout) | Safi Guard")
        await message.channel.send(
            f"⏳ {member.mention} has been given a **1 hour timeout** for spamming."
        )
        await log_event(
            message.guild,
            "⏳ SPAM AUTO-TIMEOUT (1 HOUR)",
            f"**User:** {member.mention} (`{member.id}`)\n**Channel:** {message.channel.mention}\n**Duration:** `1 Hour (60 Minutes)`",
            color=0xa855f7
        )
    except discord.Forbidden:
        await log_event(
            message.guild,
            "⚠️ MISSING TIMEOUT PERMISSION",
            f"Spam from {member.mention} detected, but I lack `Moderate Members` permission or role hierarchy.",
            color=0xf59e0b
        )

# ==========================================================
#   5. MESSAGE LISTENER (TRIVIA ANSWER + AUTO-MODERATION)
# ==========================================================
@bot.event
async def on_message(message):
    if message.author.bot or not message.guild:
        return

    member = message.author
    content = (message.content or "").strip()

    # Check if an active 2-hour hard question exists in this channel
    q_state = active_questions.get(message.channel.id)
    if q_state and not q_state["solved"] and not content.startswith("!"):
        expected = q_state["answer"].strip().lower()
        guess = content.lower()
        is_correct = (guess == expected) or (len(expected) >= 4 and expected in guess)

        # If Gemini key exists and exact match didn't trigger, check semantic equivalence
        if not is_correct and get_guild_api_key(message.guild.id) and len(guess) <= 120:
            verdict = call_gemini(
                f"Question: {q_state['question']}\nExpected answer: {q_state['answer']}\nUser guess: {content}\n"
                "Reply strictly with YES if the user guess is correct, otherwise NO.",
                guild_id=message.guild.id
            )
            if verdict and verdict.strip().upper().startswith("YES"):
                is_correct = True

        if is_correct:
            q_state["solved"] = True
            user_levels[(message.guild.id, member.id)] += 1
            new_lvl = user_levels[(message.guild.id, member.id)]
            await message.reply(f"✅ **Correct Answer!** {member.mention} solved it and rose to **Level {new_lvl}**! 🏆")
            await send_levelup_notification(message.guild, member, new_lvl, fallback_channel=message.channel)

    is_privileged = (
        member.id == message.guild.owner_id
        or member.guild_permissions.administrator
        or member.guild_permissions.manage_messages
    )

    if not is_privileged and not content.lower().startswith(("!ai", "!api")):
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

        if get_guild_api_key(message.guild.id) and (URL_PATTERN.search(content) or len(content) >= 12):
            verdict = gemini_moderate_message(content, message.guild.id)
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
#   6. OWNER SETUP, AI, GAMES & MODERATION COMMANDS
# ==========================================================
def is_server_owner():
    async def predicate(ctx):
        if ctx.guild and ctx.author.id == ctx.guild.owner_id:
            return True
        await ctx.send("❌ Sirf **Server Owner** is command ko use kar sakta hai.")
        return False
    return commands.check(predicate)

@bot.command(name="api")
@is_server_owner()
async def set_api(ctx, *, raw_key: str = None):
    cleaned_key = (raw_key or "").strip()
    if cleaned_key.startswith("(") and cleaned_key.endswith(")"):
        cleaned_key = cleaned_key[1:-1].strip()

    try:
        await ctx.message.delete()
    except (discord.Forbidden, discord.HTTPException):
        pass

    if not cleaned_key:
        await ctx.send("❌ Usage: `!api YOUR_GEMINI_API_KEY`", delete_after=8)
        return

    guild_gemini_keys[ctx.guild.id] = cleaned_key
    await ctx.send(
        f"🔑 **Official Gemini API Connected** for **{ctx.guild.name}**! Ab `!ai` aur AI moderation active hain.",
        delete_after=10
    )
    await log_event(
        ctx.guild,
        "🔑 Gemini API Configured",
        f"**Server Owner:** {ctx.author.mention}\n**Status:** `CONNECTED` (`{GEMINI_MODEL}`)",
        color=0x34d399
    )

@bot.command(name="ai")
async def ai_ask(ctx, *, question: str = None):
    if not question:
        await ctx.send("❌ Sawal likho! Example: `!Ai who is elon musk`")
        return

    if not get_guild_api_key(ctx.guild.id if ctx.guild else None):
        await ctx.send(
            "⚠️ `!ai` use karne se pehle server owner ko `!api <API_KEY>` run karke official Gemini API connect karni hogi."
        )
        return

    async with ctx.typing():
        sys_inst = (
            "You are Safi Guard AI inside a Discord server built by Safi_bluetick. "
            "Provide accurate, concise, well-formatted answers suitable for a Discord embed (under 1800 chars)."
        )
        answer = call_gemini(question, system_instruction=sys_inst, json_mode=False, guild_id=ctx.guild.id if ctx.guild else None)

    if not answer:
        await ctx.send("⚠️ Gemini AI se jawab nahi mil saka. API key ya quota check karo.")
        return

    if len(answer) > 1900:
        answer = answer[:1900] + "..."

    embed = discord.Embed(
        title="🧠 Safi Guard • Gemini AI",
        color=0x22d3ee,
        timestamp=datetime.datetime.now(datetime.timezone.utc)
    )
    embed.add_field(name="❓ Question", value=question[:500], inline=False)
    embed.add_field(name="💡 Answer", value=answer, inline=False)
    embed.set_footer(text=f"Asked by {ctx.author} • Powered by Gemini & Safi_bluetick")
    await ctx.send(embed=embed)

@bot.command()
@is_server_owner()
async def security(ctx):
    security_log_channels[ctx.guild.id] = ctx.channel.id
    embed = discord.Embed(
        title="🛡️ Security Logs Channel Set",
        description=f"{ctx.channel.mention} is now set as the dedicated **Security Logs** channel for **{ctx.guild.name}**.",
        color=0x22d3ee,
        timestamp=datetime.datetime.now(datetime.timezone.utc)
    )
    embed.set_footer(text="⚡ Safi Guard • Built by Safi_bluetick")
    await ctx.send(embed=embed)

@bot.command()
@is_server_owner()
async def lvlup(ctx):
    lvlup_channels[ctx.guild.id] = ctx.channel.id
    embed = discord.Embed(
        title="⬆️ Level-Up Channel Configured",
        description=f"Profile level-up notifications will now be posted in {ctx.channel.mention}.",
        color=0x34d399,
        timestamp=datetime.datetime.now(datetime.timezone.utc)
    )
    embed.set_footer(text="⚡ Safi Guard Level System • Built by Safi_bluetick")
    await ctx.send(embed=embed)

@bot.command()
@is_server_owner()
async def question_bot(ctx):
    question_channels.add(ctx.channel.id)
    await ctx.send(
        f"🧠 **2-Hour Hard Question Bot Activated** in {ctx.channel.mention}! "
        f"Har **2 hours** mein yahan mushkil sawal aayega—sahi jawab dene wale ka profile level barhega."
    )
    await post_hard_question(ctx.channel)

@bot.command()
async def profile(ctx, member: discord.Member = None):
    target = member or ctx.author
    lvl = user_levels[(ctx.guild.id, target.id)]
    embed = discord.Embed(
        title="🪪 Safi Guard • Player Profile",
        color=0xc084fc,
        timestamp=datetime.datetime.now(datetime.timezone.utc)
    )
    embed.add_field(name="👤 Member", value=target.mention, inline=True)
    embed.add_field(name="⭐ Current Level", value=f"**Level {lvl}**", inline=True)
    embed.set_footer(text="⚡ Safi Guard • Built by Safi_bluetick")
    await ctx.send(embed=embed)

# --- Interactive Tic-Tac-Toe ---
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

        view.turn = "O" if view.turn == "X" else "X"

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

# --- Staff & Info Commands ---
@bot.command(aliases=["info", "security_info", "help"])
async def about(ctx):
    uptime_sec = int(time.time() - START_TIME)
    hours, rem = divmod(uptime_sec, 3600)
    minutes, seconds = divmod(rem, 60)

    embed = discord.Embed(
        title="🛡️ Safi Guard • AI Security & Progression System",
        description="Automated 24/7 protection, Gemini AI tools, 2-hour hard trivia levels, and staff controls.",
        color=0x22d3ee,
        timestamp=datetime.datetime.now(datetime.timezone.utc)
    )
    embed.add_field(name="🚨 Anti-Nuke", value=f"`{BAN_LIMIT}` Bans/Kicks in `{TIME_WINDOW}s` = **Auto-Ban**", inline=False)
    embed.add_field(name="⚠️ Gaali Rule", value="Warn #1 → Warn #2 → **Ban on #3**", inline=True)
    embed.add_field(name="⏳ Spam Rule", value="**1 Hour Timeout**", inline=True)
    embed.add_field(name="🏴‍☠️ Hack Links", value="**Instant Auto-Ban**", inline=True)
    embed.add_field(name="👑 Owner Setup", value="`!api <key>`, `!security`, `!lvlup`, `!question_bot`", inline=False)
    embed.add_field(name="🛠️ Staff Cmds", value="`!ban`, `!kick`, `!timeout`, `!clear <n>`, `!lockdown`, `!unlock`", inline=False)
    embed.add_field(name="🎮 Fun & AI", value="`!ai <question>`, `!ttt [@user]`, `!profile [@user]`", inline=False)
    embed.add_field(name="⏱️ Uptime & Ping", value=f"`{hours}h {minutes}m {seconds}s` • `{round(bot.latency * 1000)}ms`", inline=True)
    embed.add_field(name="👨‍💻 Created By", value="**Safi_bluetick**", inline=True)
    embed.set_footer(text="⚡ Engineered & Designed by Safi_bluetick")
    await ctx.send(embed=embed)

@bot.command()
@commands.has_permissions(manage_messages=True)
async def clear(ctx, *args):
    if not args:
        await ctx.send("❌ Count batao! Example: `!clear 12` ya `!clear amount 12`", delete_after=6)
        return

    amount = None
    for token in args:
        if token.isdigit():
            amount = int(token)
            break

    if amount is None or amount < 1 or amount > 100:
        await ctx.send("❌ Valid number `1` se `100` ke darmiyan likho (e.g., `!clear 12`).", delete_after=6)
        return

    try:
        await ctx.message.delete()
    except (discord.Forbidden, discord.HTTPException):
        pass

    deleted = await ctx.channel.purge(limit=amount)
    await ctx.send(f"🧹 Deleted **`{len(deleted)}`** message(s) by {ctx.author.mention}.", delete_after=5)
    await log_event(
        ctx.guild,
        "🧹 Messages Cleared",
        f"**Channel:** {ctx.channel.mention}\n**Staff:** {ctx.author.mention}\n**Deleted:** `{len(deleted)}` messages",
        color=0x22d3ee
    )

@bot.command()
@commands.has_permissions(ban_members=True)
async def ban(ctx, member: discord.Member, *, reason="Violated server rules"):
    ok, diag = can_bot_moderate_member(ctx.guild, member)
    if not ok:
        await ctx.send(f"❌ {diag}")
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
        await ctx.send("❌ Missing `Ban Members` permission or role hierarchy.")

@bot.command()
@commands.has_permissions(kick_members=True)
async def kick(ctx, member: discord.Member, *, reason="Violated server rules"):
    ok, diag = can_bot_moderate_member(ctx.guild, member)
    if not ok:
        await ctx.send(f"❌ {diag}")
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
        await ctx.send("❌ Missing `Kick Members` permission or role hierarchy.")

@bot.command()
@commands.has_permissions(moderate_members=True)
async def timeout(ctx, member: discord.Member, minutes: int = 60, *, reason="Timed out by moderator"):
    if minutes <= 0 or minutes > 40320:
        await ctx.send("❌ Minutes `1` se `40320` (28 days) ke darmiyan hone chahiye.")
        return
    ok, diag = can_bot_moderate_member(ctx.guild, member)
    if not ok:
        await ctx.send(f"❌ {diag}")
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
        await ctx.send(
            "❌ Missing `Moderate Members` permission or role hierarchy. "
            "Check karo ke bot ki permission mein **Moderate Members** ON ho aur **SAFI GUARD** ka role target user ke role se upar ho."
        )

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
    if isinstance(error, commands.CheckFailure):
        return
    elif isinstance(error, commands.MissingPermissions):
        await ctx.send("❌ Sirf staff members is command ko use kar sakte hain.")
    elif isinstance(error, commands.MemberNotFound):
        await ctx.send("❌ Member nahi mila. Valid `@user` mention karo.")
    elif isinstance(error, commands.BadArgument):
        await ctx.send("❌ Ghalat input. Command format check karo (e.g., `!timeout @user 60 spam`).")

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
