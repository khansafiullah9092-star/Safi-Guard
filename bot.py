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
#   1. NEON ANIMATED 24/7 KEEP-ALIVE WEB DASHBOARD
# ==========================================================
app = Flask('')
START_TIME = time.time()

DASHBOARD_HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Safi Guard • Neon AI Security Core</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; font-family: 'Inter', 'Segoe UI', system-ui, sans-serif; }
        body {
            min-height: 100vh;
            background: #03050c;
            color: #f8fafc;
            display: flex;
            align-items: center;
            justify-content: center;
            overflow: hidden;
            position: relative;
        }
        .neon-grid {
            position: fixed;
            inset: -100%;
            width: 300%;
            height: 300%;
            background-image:
                linear-gradient(rgba(0, 245, 255, 0.08) 1px, transparent 1px),
                linear-gradient(90deg, rgba(191, 90, 242, 0.08) 1px, transparent 1px);
            background-size: 44px 44px;
            animation: gridScroll 24s linear infinite;
            z-index: 0;
        }
        @keyframes gridScroll {
            0% { transform: translate(0, 0); }
            100% { transform: translate(-44px, -44px); }
        }
        .neon-orb {
            position: fixed;
            border-radius: 50%;
            filter: blur(115px);
            opacity: 0.45;
            z-index: 0;
            animation: orbDrift 8s ease-in-out infinite alternate;
        }
        .orb-cyan { width: 340px; height: 340px; background: #00f5ff; top: 6%; left: 10%; }
        .orb-pink { width: 360px; height: 360px; background: #d946ef; bottom: 8%; right: 10%; animation-delay: 2s; }
        .orb-lime { width: 250px; height: 250px; background: #10b981; top: 52%; left: 48%; animation-delay: 4s; }
        @keyframes orbDrift {
            0% { transform: translate(0, 0) scale(1); }
            100% { transform: translate(24px, -26px) scale(1.12); }
        }
        .neon-card {
            position: relative;
            z-index: 2;
            width: 92%;
            max-width: 560px;
            padding: 2.5rem 2rem;
            border-radius: 28px;
            background: rgba(8, 13, 26, 0.72);
            backdrop-filter: blur(22px);
            -webkit-backdrop-filter: blur(22px);
            border: 1.5px solid rgba(0, 245, 255, 0.45);
            box-shadow:
                0 0 25px rgba(0, 245, 255, 0.22),
                0 0 60px rgba(217, 70, 239, 0.14),
                0 25px 75px rgba(0, 0, 0, 0.8);
            text-align: center;
            overflow: hidden;
            animation: cardNeonPulse 4s ease-in-out infinite alternate;
        }
        @keyframes cardNeonPulse {
            0% {
                border-color: rgba(0, 245, 255, 0.45);
                box-shadow: 0 0 22px rgba(0, 245, 255, 0.22), 0 0 50px rgba(217, 70, 239, 0.12), 0 25px 75px rgba(0, 0, 0, 0.8);
            }
            100% {
                border-color: rgba(217, 70, 239, 0.65);
                box-shadow: 0 0 32px rgba(217, 70, 239, 0.3), 0 0 65px rgba(0, 245, 255, 0.18), 0 25px 75px rgba(0, 0, 0, 0.8);
            }
        }
        .laser-sweep {
            position: absolute;
            left: -25%;
            width: 150%;
            height: 64px;
            background: linear-gradient(180deg, transparent, rgba(0, 245, 255, 0.18), rgba(217, 70, 239, 0.14), transparent);
            animation: laserMove 5s linear infinite;
            pointer-events: none;
        }
        @keyframes laserMove {
            0% { top: -25%; }
            100% { top: 120%; }
        }
        .neon-emblem {
            position: relative;
            width: 90px;
            height: 90px;
            margin: 0 auto 1.15rem;
            border-radius: 26px;
            display: flex;
            align-items: center;
            justify-content: center;
            background: rgba(0, 245, 255, 0.08);
            border: 1.5px solid #00f5ff;
            box-shadow: 0 0 20px rgba(0, 245, 255, 0.55), inset 0 0 18px rgba(217, 70, 239, 0.35);
            animation: emblemHover 3s ease-in-out infinite;
        }
        .neon-emblem span {
            font-size: 2.6rem;
            filter: drop-shadow(0 0 10px rgba(0, 245, 255, 0.85));
        }
        @keyframes emblemHover {
            0%, 100% { transform: translateY(0) scale(1); }
            50% { transform: translateY(-6px) scale(1.05); }
        }
        .neon-title {
            font-size: 2.05rem;
            font-weight: 900;
            letter-spacing: 2px;
            background: linear-gradient(90deg, #00f5ff, #e879f9, #34d399, #00f5ff);
            background-size: 260% auto;
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            text-shadow: 0 0 24px rgba(0, 245, 255, 0.25);
            animation: neonFlow 5s linear infinite;
        }
        @keyframes neonFlow {
            0% { background-position: 0% center; }
            100% { background-position: 260% center; }
        }
        .subtext { margin-top: 0.35rem; font-size: 0.9rem; color: #94a3b8; }
        .online-tag {
            display: inline-flex;
            align-items: center;
            gap: 8px;
            margin-top: 1rem;
            padding: 6px 18px;
            border-radius: 999px;
            background: rgba(16, 185, 129, 0.14);
            border: 1px solid #34d399;
            box-shadow: 0 0 18px rgba(52, 211, 153, 0.35);
            color: #6ee7b7;
            font-size: 0.8rem;
            font-weight: 800;
            letter-spacing: 0.8px;
        }
        .neon-dot {
            width: 9px;
            height: 9px;
            border-radius: 50%;
            background: #34d399;
            box-shadow: 0 0 12px #34d399, 0 0 24px #34d399;
            animation: dotGlow 1.3s infinite;
        }
        @keyframes dotGlow {
            0%, 100% { transform: scale(1); opacity: 1; }
            50% { transform: scale(1.4); opacity: 0.45; }
        }
        .stats-row {
            display: grid;
            grid-template-columns: repeat(4, 1fr);
            gap: 10px;
            margin-top: 1.5rem;
        }
        .stat-box {
            background: rgba(3, 7, 18, 0.75);
            border: 1px solid rgba(0, 245, 255, 0.22);
            border-radius: 15px;
            padding: 12px 6px;
            transition: transform 0.22s ease, border-color 0.22s ease, box-shadow 0.22s ease;
        }
        .stat-box:hover {
            transform: translateY(-4px);
            border-color: #00f5ff;
            box-shadow: 0 0 18px rgba(0, 245, 255, 0.3);
        }
        .stat-k { font-size: 0.64rem; text-transform: uppercase; letter-spacing: 0.8px; color: #94a3b8; }
        .stat-v { margin-top: 5px; font-size: 0.92rem; font-weight: 800; }
        .footer-bar {
            margin-top: 1.6rem;
            padding-top: 1.1rem;
            border-top: 1px solid rgba(148, 163, 184, 0.16);
            font-size: 0.88rem;
            color: #cbd5e1;
        }
        .neon-creator {
            color: #00f5ff;
            font-weight: 800;
            text-shadow: 0 0 10px rgba(0, 245, 255, 0.8), 0 0 22px rgba(217, 70, 239, 0.5);
        }
        @media (max-width: 520px) {
            .stats-row { grid-template-columns: repeat(2, 1fr); }
        }
    </style>
</head>
<body>
    <div class="neon-grid"></div>
    <div class="neon-orb orb-cyan"></div>
    <div class="neon-orb orb-pink"></div>
    <div class="neon-orb orb-lime"></div>

    <div class="neon-card">
        <div class="laser-sweep"></div>
        <div class="neon-emblem"><span>🛡️</span></div>
        <div class="neon-title">SAFI GUARD</div>
        <p class="subtext">Neon AI Security • Anti-Nuke • 2H Hard Trivia Engine</p>
        <div class="online-tag"><span class="neon-dot"></span> NEON SHIELD ONLINE</div>

        <div class="stats-row">
            <div class="stat-box">
                <div class="stat-k">Anti-Nuke</div>
                <div class="stat-v" style="color:#00f5ff;">3 / 60s</div>
            </div>
            <div class="stat-box">
                <div class="stat-k">Spam Mute</div>
                <div class="stat-v" style="color:#34d399;">1 Hour</div>
            </div>
            <div class="stat-box">
                <div class="stat-k">Abuse Limit</div>
                <div class="stat-v" style="color:#e879f9;">3 Strikes</div>
            </div>
            <div class="stat-box">
                <div class="stat-k">Uptime</div>
                <div class="stat-v" id="uptime" style="color:#fbbf24;">00:00:00</div>
            </div>
        </div>

        <div class="footer-bar">
            Built &amp; Tuned by <span class="neon-creator">Safi_bluetick</span> ⚡
        </div>
    </div>

    <script>
        const bootSec = Math.floor(Date.now() / 1000);
        function refreshClock() {
            const elapsed = Math.max(0, Math.floor(Date.now() / 1000) - bootSec);
            const h = String(Math.floor(elapsed / 3600)).padStart(2, '0');
            const m = String(Math.floor((elapsed % 3600) / 60)).padStart(2, '0');
            const s = String(elapsed % 60).padStart(2, '0');
            document.getElementById('uptime').textContent = `${h}:${m}:${s}`;
        }
        setInterval(refreshClock, 1000);
        refreshClock();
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

def call_gemini(
    prompt: str,
    system_instruction: str = "",
    json_mode: bool = False,
    guild_id: int | None = None,
    return_error: bool = False,
):
    api_key = get_guild_api_key(guild_id)
    if not api_key:
        return (None, "Gemini API key is not configured.") if return_error else None

    models_to_try = [GEMINI_MODEL, "gemini-2.5-flash", "gemini-2.5-flash-lite"]
    seen = set()
    ordered_models = []
    for m in models_to_try:
        m = m.strip()
        if m and m not in seen:
            seen.add(m)
            ordered_models.append(m)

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

    headers = {
        "Content-Type": "application/json",
        "x-goog-api-key": api_key,
    }

    last_err = "Unknown Gemini API error"
    for model_name in ordered_models:
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{model_name}:generateContent"
        try:
            resp = requests.post(url, headers=headers, json=payload, timeout=15)
            if resp.status_code == 200:
                data = resp.json()
                candidates = data.get("candidates", [])
                if candidates:
                    parts = candidates[0].get("content", {}).get("parts", [])
                    text = "".join(p.get("text", "") for p in parts if "text" in p).strip()
                    if text:
                        return (text, None) if return_error else text
            else:
                try:
                    err_msg = resp.json().get("error", {}).get("message", resp.text[:180])
                except Exception:
                    err_msg = resp.text[:180]
                last_err = f"HTTP {resp.status_code} ({model_name}): {err_msg}"
                print(f"⚠️ Gemini {last_err}")
                if resp.status_code not in (404, 400):
                    break
        except Exception as e:
            last_err = f"Network/Request error ({model_name}): {e}"
            print(f"⚠️ {last_err}")

    return (None, last_err) if return_error else None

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

security_log_channels: dict[int, int] = {}   # {guild_id: channel_id}
lvlup_channels: dict[int, int] = {}          # {guild_id: channel_id}
question_channels: set[int] = set()          # set of channel_ids running 2-hour challenges
active_questions: dict[int, dict] = {}       # {channel_id: {"message_id": int, "question": str, "answer": str, "solved": bool}}
user_levels: dict[tuple[int, int], int] = defaultdict(lambda: 1)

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
    ("In cryptography, which asymmetric signature algorithm relies on the Elliptic Curve Discrete Logarithm Problem?", "ecdsa"),
    ("Which HTTP status code indicates 'Too Many Requests' for rate limiting?", "429"),
    ("Which data structure supports FIFO ordering and amortized O(1) operations using two LIFO stacks?", "queue"),
    ("In the OSI networking model, which layer handles logical IP addressing and packet routing?", "network"),
]

PRESENCES = [
    discord.Activity(type=discord.ActivityType.watching, name="🛡️ Safi Guard Neon AI | 24/7"),
    discord.Activity(type=discord.ActivityType.listening, name="⚡ !ai • !ttt • !clear • Anti-Nuke"),
    discord.Activity(type=discord.ActivityType.playing, name="💻 Crafted by Safi_bluetick"),
]

def get_security_channel(guild: discord.Guild):
    if not guild:
        return None
    cid = security_log_channels.get(guild.id, DEFAULT_LOG_CHANNEL_ID)
    return guild.get_channel(cid) if cid else None

async def log_event(guild: discord.Guild, title: str, desc: str, color: int = 0x00f5ff):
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
            title="⚡ LEVEL UP UNLOCKED!",
            description=f"{member.mention} solved the hard challenge and leveled up!",
            color=0x34d399,
            timestamp=datetime.datetime.now(datetime.timezone.utc)
        )
        embed.add_field(name="👤 Player", value=member.mention, inline=True)
        embed.add_field(name="🌟 New Level", value=f"**Level {new_level}**", inline=True)
        embed.set_footer(text="⚡ Safi Guard Progression • Built by Safi_bluetick")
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

    embed = discord.Embed(
        title="🧠 SAFI GUARD • 2-HOUR HARD CHALLENGE",
        description=f"**{q_text}**\n\n*First member to post the right answer levels up and clears this prompt automatically!*",
        color=0xd946ef,
        timestamp=datetime.datetime.now(datetime.timezone.utc)
    )
    embed.add_field(name="⏱️ Interval", value="Every 2 Hours", inline=True)
    embed.add_field(name="🏆 Reward", value="+1 Profile Level", inline=True)
    embed.set_footer(text="⚡ Safi Guard Challenge • Built by Safi_bluetick")
    q_msg = await channel.send(embed=embed)

    active_questions[channel.id] = {
        "message_id": q_msg.id,
        "question": q_text,
        "answer": ans_text,
        "solved": False
    }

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
    print("   🛡️ SAFI GUARD NEON AI IS NOW ONLINE")
    print(f"   🤖 Bot Account : {bot.user}")
    print("   ⚡ Developer   : Safi_bluetick")
    print("==============================================")
    if not cycle_presence.is_running():
        cycle_presence.start()
    if not scheduled_hard_questions.is_running():
        scheduled_hard_questions.start()

# ==========================================================
#   4. MODERATION & AUTO-MODERATION ENGINE
# ==========================================================
def can_bot_moderate_member(guild: discord.Guild, target: discord.Member) -> tuple[bool, str]:
    me = guild.me
    if not me:
        return False, "Bot member context is unavailable."
    if target.id == guild.owner_id:
        return False, "Cannot moderate the server owner."
    if target.id == me.id:
        return False, "Cannot moderate myself."
    if me.top_role <= target.top_role:
        return False, (
            f"Role hierarchy block: move **SAFI GUARD** above **{target.top_role.name}** "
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
                f"{actor.mention} crossed `{BAN_LIMIT}` {action_type}s, but role hierarchy prevents banning.",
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
            f"⚠️ {member.mention}, **Warning #{strikes}/{GAALI_BAN_STRIKES}**: Abusive language is prohibited! "
            f"({GAALI_BAN_STRIKES - strikes} warning(s) remaining before auto-ban)."
        )
        await log_event(
            message.guild,
            f"⚠️ ABUSE WARNING #{strikes}/{GAALI_BAN_STRIKES}",
            f"**User:** {member.mention} (`{member.id}`)\n**Channel:** {message.channel.mention}\n**Reason:** `{reason}`",
            color=0xf59e0b
        )
    else:
        try:
            await message.guild.ban(
                member,
                reason=f"Auto-Mod: Reached {GAALI_BAN_STRIKES} abuse strikes ({reason}) | Safi Guard"
            )
            gaali_strikes[member.id] = 0
            await message.channel.send(
                f"🔨 {member.mention} reached **{GAALI_BAN_STRIKES}/3 abuse warnings** and has been **banned**."
            )
            await log_event(
                message.guild,
                "🔨 3RD STRIKE AUTO-BAN",
                f"**User:** {member.mention} (`{member.id}`)\n**Channel:** {message.channel.mention}\n**Action:** `BANNED AFTER 3 WARNINGS`",
                color=0xef4444
            )
        except discord.Forbidden:
            await log_event(
                message.guild,
                "⚠️ MISSING BAN PERMISSION",
                f"{member.mention} reached `{GAALI_BAN_STRIKES}` abuse strikes, but role hierarchy prevents banning.",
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
            f"🔨 {member.mention} was **banned** for posting a hacking or malicious link."
        )
        await log_event(
            message.guild,
            "🏴‍☠️ MALICIOUS LINK AUTO-BAN",
            f"**User:** {member.mention} (`{member.id}`)\n**Channel:** {message.channel.mention}\n**Reason:** `{reason}`",
            color=0xef4444
        )
    except discord.Forbidden:
        await log_event(
            message.guild,
            "⚠️ MISSING BAN PERMISSION",
            f"Malicious link from {member.mention} detected, but role hierarchy prevents banning.",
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
            f"⏳ {member.mention} has been timed out for **1 hour** due to spamming."
        )
        await log_event(
            message.guild,
            "⏳ SPAM AUTO-TIMEOUT (1 HOUR)",
            f"**User:** {member.mention} (`{member.id}`)\n**Channel:** {message.channel.mention}\n**Duration:** `1 Hour (60 Minutes)`",
            color=0xd946ef
        )
    except discord.Forbidden:
        await log_event(
            message.guild,
            "⚠️ MISSING TIMEOUT PERMISSION",
            f"Spam from {member.mention} detected, but `Moderate Members` permission or role hierarchy is missing.",
            color=0xf59e0b
        )

# ==========================================================
#   5. MESSAGE LISTENER (TRIVIA + AUTO-DELETE QUESTION + MOD)
# ==========================================================
@bot.event
async def on_message(message):
    if message.author.bot or not message.guild:
        return

    member = message.author
    content = (message.content or "").strip()

    # Check active 2-hour challenge question in this channel
    q_state = active_questions.get(message.channel.id)
    if q_state and not q_state["solved"] and not content.startswith("!"):
        expected = q_state["answer"].strip().lower()
        guess = content.lower()
        is_correct = (guess == expected) or (len(expected) >= 4 and expected in guess)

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
            q_msg_id = q_state.get("message_id")
            if q_msg_id:
                try:
                    q_msg = await message.channel.fetch_message(q_msg_id)
                    await q_msg.delete()
                except (discord.NotFound, discord.Forbidden, discord.HTTPException):
                    pass

            user_levels[(message.guild.id, member.id)] += 1
            new_lvl = user_levels[(message.guild.id, member.id)]
            await message.reply(f"✅ **Correct Answer!** {member.mention} solved it, the challenge message was removed, and your profile is now **Level {new_lvl}**! 🏆")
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
        await ctx.send("❌ Only the **Server Owner** can use this command.")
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
        f"⚡ **Gemini API Connected** for **{ctx.guild.name}**. `!ai` and AI moderation are now active.",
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
        await ctx.send("❌ Please enter a question. Example: `!Ai who is elon musk`")
        return

    if not get_guild_api_key(ctx.guild.id if ctx.guild else None):
        await ctx.send(
            "⚠️ The server owner must connect the Gemini API first using `!api <API_KEY>` before `!ai` can answer questions."
        )
        return

    async with ctx.typing():
        sys_inst = (
            "You are Safi Guard AI inside a Discord server built by Safi_bluetick. "
            "Provide accurate, clear, and concise responses suitable for a Discord embed (under 1800 characters)."
        )
        answer, err = call_gemini(
            question,
            system_instruction=sys_inst,
            json_mode=False,
            guild_id=ctx.guild.id if ctx.guild else None,
            return_error=True,
        )

    if not answer:
        await ctx.send(f"⚠️ Gemini AI error: `{err}`")
        return

    if len(answer) > 1900:
        answer = answer[:1900] + "..."

    embed = discord.Embed(
        title="⚡ Safi Guard • Neon Gemini AI",
        color=0x00f5ff,
        timestamp=datetime.datetime.now(datetime.timezone.utc)
    )
    embed.add_field(name="❓ Question", value=question[:500], inline=False)
    embed.add_field(name="💡 Answer", value=answer, inline=False)
    embed.set_footer(text=f"Requested by {ctx.author} • Powered by Gemini & Safi_bluetick")
    await ctx.send(embed=embed)

@bot.command()
@is_server_owner()
async def security(ctx):
    security_log_channels[ctx.guild.id] = ctx.channel.id
    embed = discord.Embed(
        title="🛡️ Security Logs Channel Assigned",
        description=f"{ctx.channel.mention} is now designated as the **Security Logs** channel for **{ctx.guild.name}**.",
        color=0x00f5ff,
        timestamp=datetime.datetime.now(datetime.timezone.utc)
    )
    embed.set_footer(text="⚡ Safi Guard • Built by Safi_bluetick")
    await ctx.send(embed=embed)

@bot.command()
@is_server_owner()
async def lvlup(ctx):
    lvlup_channels[ctx.guild.id] = ctx.channel.id
    embed = discord.Embed(
        title="🌟 Level-Up Channel Assigned",
        description=f"Profile level-up alerts will now be sent to {ctx.channel.mention}.",
        color=0x34d399,
        timestamp=datetime.datetime.now(datetime.timezone.utc)
    )
    embed.set_footer(text="⚡ Safi Guard Progression • Built by Safi_bluetick")
    await ctx.send(embed=embed)

@bot.command()
@is_server_owner()
async def question_bot(ctx):
    question_channels.add(ctx.channel.id)
    await ctx.send(
        f"🧠 **2-Hour Hard Challenge Activated** in {ctx.channel.mention}! "
        f"A new difficult question will post every **2 hours**, and solving it levels up the winner's profile while removing the question message."
    )
    await post_hard_question(ctx.channel)

@bot.command()
async def profile(ctx, member: discord.Member = None):
    target = member or ctx.author
    lvl = user_levels[(ctx.guild.id, target.id)]
    embed = discord.Embed(
        title="🪪 Safi Guard • Neon Player Profile",
        color=0xd946ef,
        timestamp=datetime.datetime.now(datetime.timezone.utc)
    )
    embed.add_field(name="👤 Member", value=target.mention, inline=True)
    embed.add_field(name="🌟 Profile Level", value=f"**Level {lvl}**", inline=True)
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
                await interaction.response.send_message("❌ This solo match belongs to another player.", ephemeral=True)
                return
        elif interaction.user.id != current_player.id:
            await interaction.response.send_message("❌ Wait for your turn!", ephemeral=True)
            return

        if view.board[self.idx] != " ":
            await interaction.response.send_message("❌ That cell is already taken.", ephemeral=True)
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
                status_text = f"🏆 **{view.player_x.mention} (`❌`) wins the match!**"
            else:
                winner_mention = view.player_o.mention if view.player_o else "**Safi Guard AI (`⭕`)**"
                status_text = f"🏆 {winner_mention} wins the match!"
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
                        status_text = "🤖 **Safi Guard AI (`⭕`) wins!** Run `!ttt` to play again."
                    await interaction.response.edit_message(content=status_text, view=view)
                    return
            view.turn = "X"

        next_player = view.player_x.mention if view.turn == "X" else (view.player_o.mention if view.player_o else "Safi Guard AI")
        symbol = "❌" if view.turn == "X" else "⭕"
        await interaction.response.edit_message(
            content=f"🎮 **Neon Tic-Tac-Toe** • Turn: {next_player} (`{symbol}`)",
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
        await ctx.send("❌ You cannot challenge a bot. Use `!ttt` for solo AI mode or `!ttt @user`.")
        return
    if opponent and opponent.id == ctx.author.id:
        await ctx.send("❌ You cannot challenge yourself.")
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
        title="⚡ Safi Guard • Neon AI Security & Progression Core",
        description="24/7 anti-nuke protection, Gemini AI moderation & Q&A, 2-hour hard trivia levels, and staff tools.",
        color=0x00f5ff,
        timestamp=datetime.datetime.now(datetime.timezone.utc)
    )
    embed.add_field(name="🚨 Anti-Nuke", value=f"`{BAN_LIMIT}` Bans/Kicks in `{TIME_WINDOW}s` = **Auto-Ban**", inline=False)
    embed.add_field(name="⚠️ Abuse Rule", value="Warn #1 → Warn #2 → **Ban on #3**", inline=True)
    embed.add_field(name="⏳ Spam Rule", value="**1 Hour Timeout**", inline=True)
    embed.add_field(name="🏴‍☠️ Hack Links", value="**Instant Auto-Ban**", inline=True)
    embed.add_field(name="👑 Owner Commands", value="`!api <key>`, `!security`, `!lvlup`, `!question_bot`", inline=False)
    embed.add_field(name="🛠️ Staff Commands", value="`!ban`, `!kick`, `!timeout`, `!clear <amount>`, `!lockdown`, `!unlock`", inline=False)
    embed.add_field(name="🎮 AI & Games", value="`!ai <question>`, `!ttt [@user]`, `!profile [@user]`", inline=False)
    embed.add_field(name="⏱️ Uptime & Ping", value=f"`{hours}h {minutes}m {seconds}s` • `{round(bot.latency * 1000)}ms`", inline=True)
    embed.add_field(name="👨‍💻 Created By", value="**Safi_bluetick**", inline=True)
    embed.set_footer(text="⚡ Engineered & Designed by Safi_bluetick")
    await ctx.send(embed=embed)

@bot.command()
@commands.has_permissions(manage_messages=True)
async def clear(ctx, *args):
    if not args:
        await ctx.send("❌ Specify a message count. Example: `!clear 12` or `!clear amount 12`", delete_after=6)
        return

    amount = None
    for token in args:
        if token.isdigit():
            amount = int(token)
            break

    if amount is None or amount < 1 or amount > 100:
        await ctx.send("❌ Enter a valid number between `1` and `100` (e.g., `!clear 12`).", delete_after=6)
        return

    try:
        await ctx.message.delete()
    except (discord.Forbidden, discord.HTTPException):
        pass

    deleted = await ctx.channel.purge(limit=amount)
    await ctx.send(f"🧹 Deleted **`{len(deleted)}`** message(s) by {ctx.author.mention}.", delete_after=5)
    await log_event(
        ctx.guild,
        "🧹 Messages Purged",
        f"**Channel:** {ctx.channel.mention}\n**Staff:** {ctx.author.mention}\n**Deleted:** `{len(deleted)}` messages",
        color=0x00f5ff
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
        await ctx.send("❌ Minutes must be between `1` and `40320` (28 days).")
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
            0xd946ef
        )
    except discord.Forbidden:
        await ctx.send(
            "❌ Missing `Moderate Members` permission or role hierarchy. "
            "Ensure **Moderate Members** is enabled for the bot and **SAFI GUARD** sits above the target member's role."
        )

@bot.command()
@commands.has_permissions(manage_channels=True)
async def lockdown(ctx):
    overwrite = ctx.channel.overwrites_for(ctx.guild.default_role)
    overwrite.send_messages = False
    await ctx.channel.set_permissions(ctx.guild.default_role, overwrite=overwrite)
    await ctx.send("🔒 **Channel Locked** by staff. Security lockdown active.")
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
        await ctx.send("❌ Only staff members can run this command.")
    elif isinstance(error, commands.MemberNotFound):
        await ctx.send("❌ Member not found. Mention a valid `@user`.")
    elif isinstance(error, commands.BadArgument):
        await ctx.send("❌ Invalid argument. Check the command syntax (e.g., `!timeout @user 60 spam`).")

# ==========================================================
#   7. STARTUP
# ==========================================================
if __name__ == "__main__":
    print("🌐 Starting Neon Keep-Alive Web Server...")
    keep_alive()
    time.sleep(2)

    token = os.getenv("DISCORD_TOKEN", "").strip()
    if not token:
        print("❌ ERROR: DISCORD_TOKEN environment variable is missing!")
    else:
        print("🤖 Connecting Safi Guard to Discord...")
        bot.run(token)
