import discord
from discord.ext import commands, tasks
from collections import defaultdict
import difflib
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
            background: #02040a;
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
                linear-gradient(rgba(0, 245, 255, 0.09) 1px, transparent 1px),
                linear-gradient(90deg, rgba(217, 70, 239, 0.09) 1px, transparent 1px);
            background-size: 44px 44px;
            animation: gridScroll 22s linear infinite;
            z-index: 0;
        }
        @keyframes gridScroll {
            0% { transform: translate(0, 0); }
            100% { transform: translate(-44px, -44px); }
        }
        .neon-orb {
            position: fixed;
            border-radius: 50%;
            filter: blur(120px);
            opacity: 0.48;
            z-index: 0;
            animation: orbDrift 8s ease-in-out infinite alternate;
        }
        .orb-cyan { width: 350px; height: 350px; background: #00f5ff; top: 5%; left: 8%; }
        .orb-pink { width: 380px; height: 380px; background: #d946ef; bottom: 6%; right: 8%; animation-delay: 2s; }
        .orb-lime { width: 260px; height: 260px; background: #10b981; top: 50%; left: 46%; animation-delay: 4s; }
        @keyframes orbDrift {
            0% { transform: translate(0, 0) scale(1); }
            100% { transform: translate(26px, -28px) scale(1.14); }
        }
        .neon-card {
            position: relative;
            z-index: 2;
            width: 92%;
            max-width: 580px;
            padding: 2.6rem 2.1rem;
            border-radius: 30px;
            background: rgba(6, 10, 22, 0.78);
            backdrop-filter: blur(24px);
            -webkit-backdrop-filter: blur(24px);
            border: 1.5px solid rgba(0, 245, 255, 0.55);
            box-shadow:
                0 0 28px rgba(0, 245, 255, 0.28),
                0 0 68px rgba(217, 70, 239, 0.18),
                0 25px 80px rgba(0, 0, 0, 0.85);
            text-align: center;
            overflow: hidden;
            animation: cardNeonPulse 3.6s ease-in-out infinite alternate;
        }
        @keyframes cardNeonPulse {
            0% {
                border-color: rgba(0, 245, 255, 0.55);
                box-shadow: 0 0 24px rgba(0, 245, 255, 0.25), 0 0 55px rgba(217, 70, 239, 0.15), 0 25px 80px rgba(0, 0, 0, 0.85);
            }
            100% {
                border-color: rgba(217, 70, 239, 0.78);
                box-shadow: 0 0 36px rgba(217, 70, 239, 0.36), 0 0 72px rgba(0, 245, 255, 0.22), 0 25px 80px rgba(0, 0, 0, 0.85);
            }
        }
        .laser-sweep {
            position: absolute;
            left: -25%;
            width: 150%;
            height: 70px;
            background: linear-gradient(180deg, transparent, rgba(0, 245, 255, 0.22), rgba(217, 70, 239, 0.16), transparent);
            animation: laserMove 4.6s linear infinite;
            pointer-events: none;
        }
        @keyframes laserMove {
            0% { top: -25%; }
            100% { top: 120%; }
        }
        .neon-emblem {
            position: relative;
            width: 92px;
            height: 92px;
            margin: 0 auto 1.2rem;
            border-radius: 26px;
            display: flex;
            align-items: center;
            justify-content: center;
            background: rgba(0, 245, 255, 0.09);
            border: 1.5px solid #00f5ff;
            box-shadow: 0 0 22px rgba(0, 245, 255, 0.65), inset 0 0 20px rgba(217, 70, 239, 0.4);
            animation: emblemHover 2.8s ease-in-out infinite;
        }
        .neon-emblem span {
            font-size: 2.7rem;
            filter: drop-shadow(0 0 12px rgba(0, 245, 255, 0.9));
        }
        @keyframes emblemHover {
            0%, 100% { transform: translateY(0) scale(1); }
            50% { transform: translateY(-7px) scale(1.06); }
        }
        .neon-title {
            font-size: 2.15rem;
            font-weight: 900;
            letter-spacing: 2.2px;
            background: linear-gradient(90deg, #00f5ff, #e879f9, #34d399, #00f5ff);
            background-size: 260% auto;
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            animation: neonFlow 4.8s linear infinite;
        }
        @keyframes neonFlow {
            0% { background-position: 0% center; }
            100% { background-position: 260% center; }
        }
        .subtext { margin-top: 0.4rem; font-size: 0.92rem; color: #94a3b8; }
        .online-tag {
            display: inline-flex;
            align-items: center;
            gap: 9px;
            margin-top: 1.05rem;
            padding: 7px 20px;
            border-radius: 999px;
            background: rgba(16, 185, 129, 0.16);
            border: 1.5px solid #34d399;
            box-shadow: 0 0 22px rgba(52, 211, 153, 0.4);
            color: #6ee7b7;
            font-size: 0.8rem;
            font-weight: 800;
            letter-spacing: 0.9px;
        }
        .neon-dot {
            width: 9px;
            height: 9px;
            border-radius: 50%;
            background: #34d399;
            box-shadow: 0 0 12px #34d399, 0 0 26px #34d399;
            animation: dotGlow 1.2s infinite;
        }
        @keyframes dotGlow {
            0%, 100% { transform: scale(1); opacity: 1; }
            50% { transform: scale(1.45); opacity: 0.45; }
        }
        .stats-row {
            display: grid;
            grid-template-columns: repeat(4, 1fr);
            gap: 11px;
            margin-top: 1.6rem;
        }
        .stat-box {
            background: rgba(3, 7, 18, 0.78);
            border: 1px solid rgba(0, 245, 255, 0.28);
            border-radius: 16px;
            padding: 13px 6px;
            transition: transform 0.22s ease, border-color 0.22s ease, box-shadow 0.22s ease;
        }
        .stat-box:hover {
            transform: translateY(-4px);
            border-color: #00f5ff;
            box-shadow: 0 0 20px rgba(0, 245, 255, 0.35);
        }
        .stat-k { font-size: 0.64rem; text-transform: uppercase; letter-spacing: 0.8px; color: #94a3b8; }
        .stat-v { margin-top: 6px; font-size: 0.92rem; font-weight: 800; }
        .footer-bar {
            margin-top: 1.7rem;
            padding-top: 1.15rem;
            border-top: 1px solid rgba(148, 163, 184, 0.16);
            font-size: 0.88rem;
            color: #cbd5e1;
        }
        .neon-creator {
            color: #00f5ff;
            font-weight: 800;
            text-shadow: 0 0 12px rgba(0, 245, 255, 0.85), 0 0 24px rgba(217, 70, 239, 0.55);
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
            Engineered with precision by <span class="neon-creator">Safi_bluetick</span> ⚡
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
#   2. GEMINI API CLIENT (AQ. KEY SUPPORT + gemini-3.5-flash-lite)
# ==========================================================
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite").strip()
guild_gemini_keys: dict[int, str] = {}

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
        return (None, "Gemini API key is not configured. Ask the server owner to run `!api <KEY>`.") if return_error else None

    raw_models = [GEMINI_MODEL, "gemini-3.5-flash-lite"]
    seen = set()
    ordered_models = []
    for m in raw_models:
        m = m.strip().removeprefix("models/")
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
            "maxOutputTokens": 240 if json_mode else 650,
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
#   3. DISCORD BOT CONFIGURATION, EMBED HELPER & STATE
# ==========================================================
intents = discord.Intents.default()
intents.members = True
intents.guilds = True
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents, help_command=None, case_insensitive=True)

BAN_LIMIT = 3
TIME_WINDOW = 60

SPAM_LIMIT = 5
SPAM_WINDOW = 6
SPAM_TIMEOUT_SECONDS = 3600  # 1 Hour

GAALI_BAN_STRIKES = 3
QUESTION_INTERVAL_SECONDS = 7200  # 2 Hours

env_log_id = os.getenv("LOG_CHANNEL_ID", "0").strip()
DEFAULT_LOG_CHANNEL_ID = int(env_log_id) if env_log_id.isdigit() else 0

security_log_channels: dict[int, int] = {}
lvlup_channels: dict[int, int] = {}
question_channels: set[int] = set()
active_questions: dict[int, dict] = {}
user_levels: dict[tuple[int, int], int] = defaultdict(lambda: 1)

nuke_tracker = defaultdict(list)
spam_tracker = defaultdict(list)
gaali_strikes = defaultdict(int)

COMMAND_USAGE = {
    "about": ("!about", "Show bot uptime, latency, active AI model, and status.", "Public"),
    "help": ("!help", "Display the full command manual and usage guide.", "Public"),
    "ai": ("!ai <question>", "Ask Gemini AI a question (e.g., `!ai who is elon musk`).", "Public"),
    "ttt": ("!ttt [@user]", "Play Neon Tic-Tac-Toe solo vs AI or vs a friend.", "Public"),
    "profile": ("!profile [@user]", "Inspect a member's avatar, level, and abuse strikes.", "Public"),
    "clear": ("!clear <amount>", "Bulk-delete 1–100 messages in the channel (e.g., `!clear 12`).", "Staff"),
    "ban": ("!ban @user [reason]", "Ban a member from the server.", "Staff"),
    "unban": ("!unban <user_id_or_name> [reason]", "Unban a user by ID or username.", "Staff"),
    "bans": ("!bans", "List currently banned users with IDs and reasons.", "Staff"),
    "kick": ("!kick @user [reason]", "Kick a member from the server.", "Staff"),
    "timeout": ("!timeout @user [minutes] [reason]", "Timeout a member (default 60 minutes).", "Staff"),
    "lockdown": ("!lockdown", "Lock the current channel for @everyone.", "Staff"),
    "unlock": ("!unlock", "Unlock the current channel for @everyone.", "Staff"),
    "api": ("!api <API_KEY>", "Connect the official Gemini API key for this server.", "Owner"),
    "security": ("!security", "Set the current channel as the exclusive Security Logs channel.", "Owner"),
    "lvlup": ("!lvlup", "Set the current channel for level-up notifications.", "Owner"),
    "question_bot": ("!question_bot", "Start 2-hour hard trivia challenges in this channel.", "Owner"),
}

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
    discord.Activity(type=discord.ActivityType.watching, name="⚡ Safi Guard Neon AI | !help"),
    discord.Activity(type=discord.ActivityType.listening, name="🛡️ Anti-Nuke • !ai • !ttt"),
    discord.Activity(type=discord.ActivityType.playing, name="💻 Crafted by Safi_bluetick"),
]

def neon_embed(title: str, description: str = "", color: int = 0x00f5ff, target_user=None) -> discord.Embed:
    embed = discord.Embed(
        title=title,
        description=description,
        color=color,
        timestamp=datetime.datetime.now(datetime.timezone.utc)
    )
    if target_user is not None:
        embed.set_thumbnail(url=target_user.display_avatar.url)
        embed.set_author(name=f"{target_user.display_name}", icon_url=target_user.display_avatar.url)
    embed.set_footer(text="⚡ Safi Guard Neon Core • Built by Safi_bluetick")
    return embed

def get_security_channel(guild: discord.Guild):
    """
    Returns ONLY the designated security logs channel for the guild.
    Falls back to LOG_CHANNEL_ID only if !security has not been set.
    """
    if not guild:
        return None
    cid = security_log_channels.get(guild.id, DEFAULT_LOG_CHANNEL_ID)
    return guild.get_channel(cid) if cid else None

async def send_security_log(guild: discord.Guild, title: str, desc: str, color: int = 0x00f5ff, target_user=None):
    """
    Sends security/moderation audit logs strictly to the security logs channel.
    """
    ch = get_security_channel(guild)
    if ch:
        embed = neon_embed(title, desc, color=color, target_user=target_user)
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
        embed = neon_embed(
            "⚡ LEVEL UP UNLOCKED!",
            f"{member.mention} solved the 2-hour hard challenge and leveled up!",
            color=0x34d399,
            target_user=member
        )
        embed.add_field(name="👤 Player", value=member.mention, inline=True)
        embed.add_field(name="🌟 New Level", value=f"**Level {new_level}**", inline=True)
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

    embed = neon_embed(
        "🧠 SAFI GUARD • 2-HOUR HARD CHALLENGE",
        f"**{q_text}**\n\n*First member to answer correctly levels up and auto-deletes this question!*",
        color=0xd946ef
    )
    embed.add_field(name="⏱️ Interval", value="Every 2 Hours", inline=True)
    embed.add_field(name="🏆 Reward", value="+1 Profile Level", inline=True)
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
            await send_security_log(
                guild,
                "🚨 ANTI-NUKE AUTO-BAN TRIGGERED",
                f"**User:** {actor.mention} (`{actor.id}`)\n"
                f"**Trigger:** `{len(nuke_tracker[actor.id])}` {action_type}s inside `{TIME_WINDOW}s`\n"
                f"**Result:** `BANNED FROM SERVER` 🔨",
                color=0xef4444,
                target_user=actor
            )
            nuke_tracker[actor.id].clear()
        except discord.Forbidden:
            await send_security_log(
                guild,
                "⚠️ ANTI-NUKE PERMISSION ALERT",
                f"{actor.mention} crossed `{BAN_LIMIT}` {action_type}s, but role hierarchy prevents banning.",
                color=0xf59e0b,
                target_user=actor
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
        embed = neon_embed(
            f"⚠️ ABUSE WARNING #{strikes}/{GAALI_BAN_STRIKES}",
            f"{member.mention}, abusive language is strictly prohibited.\n"
            f"**Remaining warnings before auto-ban:** `{GAALI_BAN_STRIKES - strikes}`",
            color=0xf59e0b,
            target_user=member
        )
        await message.channel.send(embed=embed)
        await send_security_log(
            message.guild,
            f"⚠️ ABUSE WARNING #{strikes}/{GAALI_BAN_STRIKES}",
            f"**User:** {member.mention} (`{member.id}`)\n**Channel:** {message.channel.mention}\n**Reason:** `{reason}`",
            color=0xf59e0b,
            target_user=member
        )
    else:
        try:
            await message.guild.ban(
                member,
                reason=f"Auto-Mod: Reached {GAALI_BAN_STRIKES} abuse strikes ({reason}) | Safi Guard"
            )
            gaali_strikes[member.id] = 0
            embed = neon_embed(
                "🔨 3RD STRIKE AUTO-BAN",
                f"{member.mention} reached **{GAALI_BAN_STRIKES}/3 abuse warnings** and has been **banned**.",
                color=0xef4444,
                target_user=member
            )
            await message.channel.send(embed=embed)
            await send_security_log(
                message.guild,
                "🔨 3RD STRIKE AUTO-BAN",
                f"**User:** {member.mention} (`{member.id}`)\n**Channel:** {message.channel.mention}\n**Action:** `BANNED AFTER 3 WARNINGS`",
                color=0xef4444,
                target_user=member
            )
        except discord.Forbidden:
            await send_security_log(
                message.guild,
                "⚠️ MISSING BAN PERMISSION",
                f"{member.mention} reached `{GAALI_BAN_STRIKES}` abuse strikes, but role hierarchy prevents banning.",
                color=0xf59e0b,
                target_user=member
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
        embed = neon_embed(
            "🏴‍☠️ MALICIOUS LINK AUTO-BAN",
            f"{member.mention} was **banned immediately** for posting a hacking or malicious link.",
            color=0xef4444,
            target_user=member
        )
        await message.channel.send(embed=embed)
        await send_security_log(
            message.guild,
            "🏴‍☠️ MALICIOUS LINK AUTO-BAN",
            f"**User:** {member.mention} (`{member.id}`)\n**Channel:** {message.channel.mention}\n**Reason:** `{reason}`",
            color=0xef4444,
            target_user=member
        )
    except discord.Forbidden:
        await send_security_log(
            message.guild,
            "⚠️ MISSING BAN PERMISSION",
            f"Malicious link from {member.mention} detected, but role hierarchy prevents banning.",
            color=0xf59e0b,
            target_user=member
        )

async def apply_spam_timeout(message, member, reason="Spamming"):
    try:
        await message.delete()
    except discord.Forbidden:
        pass
    ok, diag = can_bot_moderate_member(message.guild, member)
    if not ok:
        await send_security_log(message.guild, "⚠️ AUTO-TIMEOUT SKIPPED", f"{member.mention}: {diag}", color=0xf59e0b, target_user=member)
        return
    try:
        until = discord.utils.utcnow() + datetime.timedelta(seconds=SPAM_TIMEOUT_SECONDS)
        await member.timeout(until, reason=f"Auto-Mod: {reason} (1 Hour Timeout) | Safi Guard")
        embed = neon_embed(
            "⏳ SPAM AUTO-TIMEOUT",
            f"{member.mention} has been timed out for **1 hour** due to spamming.",
            color=0xd946ef,
            target_user=member
        )
        await message.channel.send(embed=embed)
        await send_security_log(
            message.guild,
            "⏳ SPAM AUTO-TIMEOUT (1 HOUR)",
            f"**User:** {member.mention} (`{member.id}`)\n**Channel:** {message.channel.mention}\n**Duration:** `1 Hour (60 Minutes)`",
            color=0xd946ef,
            target_user=member
        )
    except discord.Forbidden:
        await send_security_log(
            message.guild,
            "⚠️ MISSING TIMEOUT PERMISSION",
            f"Spam from {member.mention} detected, but `Moderate Members` permission or role hierarchy is missing.",
            color=0xf59e0b,
            target_user=member
        )

# ==========================================================
#   5. MESSAGE LISTENER (TRIVIA + AUTO-DELETE + AI MOD)
# ==========================================================
@bot.event
async def on_message(message):
    if message.author.bot or not message.guild:
        return

    member = message.author
    content = (message.content or "").strip()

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
            win_embed = neon_embed(
                "✅ CHALLENGE SOLVED!",
                f"{member.mention} answered correctly! The question message was removed.\n"
                f"**New Profile Level:** `Level {new_lvl}` 🏆",
                color=0x34d399,
                target_user=member
            )
            await message.reply(embed=win_embed)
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
#   6. OWNER SETUP, AI, GAMES, HELP & MODERATION COMMANDS
# ==========================================================
def is_server_owner():
    async def predicate(ctx):
        if ctx.guild and ctx.author.id == ctx.guild.owner_id:
            return True
        await ctx.send(embed=neon_embed("❌ Access Denied", "Only the **Server Owner** can use this command.", color=0xef4444, target_user=ctx.author))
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
        embed=neon_embed(
            "🔑 Gemini API Connected",
            f"Official Gemini API is now active for **{ctx.guild.name}** (`{GEMINI_MODEL}`).\n`!ai` and AI moderation are ready!",
            color=0x34d399,
            target_user=ctx.author
        ),
        delete_after=10
    )
    await send_security_log(
        ctx.guild,
        "🔑 Gemini API Configured",
        f"**Server Owner:** {ctx.author.mention}\n**Model:** `{GEMINI_MODEL}`\n**Status:** `CONNECTED`",
        color=0x34d399,
        target_user=ctx.author
    )

@bot.command(name="ai")
async def ai_ask(ctx, *, question: str = None):
    if not question:
        await ctx.send("❌ Please provide a question. Example: `!ai who is elon musk`")
        return

    if not get_guild_api_key(ctx.guild.id if ctx.guild else None):
        await ctx.send(
            "⚠️ The server owner must connect the Gemini API first using `!api <API_KEY>` before `!ai` can respond."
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

    embed = neon_embed("⚡ Safi Guard • Neon Gemini AI", color=0x00f5ff, target_user=ctx.author)
    embed.add_field(name="❓ Question", value=question[:500], inline=False)
    embed.add_field(name="💡 Answer", value=answer, inline=False)
    await ctx.send(embed=embed)

@bot.command()
@is_server_owner()
async def security(ctx):
    security_log_channels[ctx.guild.id] = ctx.channel.id
    await ctx.send(
        embed=neon_embed(
            "🛡️ Security Logs Channel Assigned",
            f"{ctx.channel.mention} is now the **exclusive Security Logs** channel for **{ctx.guild.name}**.\n"
            f"All moderation and anti-nuke audit logs will be sent here only.",
            color=0x00f5ff,
            target_user=ctx.author
        )
    )

@bot.command()
@is_server_owner()
async def lvlup(ctx):
    lvlup_channels[ctx.guild.id] = ctx.channel.id
    await ctx.send(
        embed=neon_embed(
            "🌟 Level-Up Channel Assigned",
            f"Profile level-up alerts will now be posted in {ctx.channel.mention}.",
            color=0x34d399,
            target_user=ctx.author
        )
    )

@bot.command()
@is_server_owner()
async def question_bot(ctx):
    question_channels.add(ctx.channel.id)
    await ctx.send(
        embed=neon_embed(
            "🧠 2-Hour Hard Challenge Activated",
            f"A new hard trivia question will post in {ctx.channel.mention} every **2 hours**.\n"
            f"Solving it auto-deletes the question and levels up the winner's profile!",
            color=0xd946ef,
            target_user=ctx.author
        )
    )
    await post_hard_question(ctx.channel)

@bot.command()
async def profile(ctx, member: discord.Member = None):
    target = member or ctx.author
    lvl = user_levels[(ctx.guild.id, target.id)]
    strikes = gaali_strikes.get(target.id, 0)
    embed = neon_embed("🪪 Neon Player Profile", color=0xd946ef, target_user=target)
    embed.add_field(name="👤 Member", value=target.mention, inline=True)
    embed.add_field(name="🌟 Level", value=f"**Level {lvl}**", inline=True)
    embed.add_field(name="⚠️ Abuse Strikes", value=f"`{strikes}/{GAALI_BAN_STRIKES}`", inline=True)
    embed.add_field(name="🆔 User ID", value=f"`{target.id}`", inline=False)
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
        msg = f"🎮 **Neon Tic-Tac-Toe Started!** {ctx.author.mention} (`❌`) vs {opponent.mention} (`⭕`)\nTurn: {ctx.author.mention} (`❌`)"
    else:
        msg = f"🎮 **Solo Tic-Tac-Toe Started!** {ctx.author.mention} (`❌`) vs **Safi Guard AI** (`⭕`)\nTurn: {ctx.author.mention} (`❌`)"
    await ctx.send(msg, view=view)

# --- Help & About Commands ---
@bot.command(name="help", aliases=["commands", "cmds"])
async def help_cmd(ctx):
    embed = neon_embed(
        "📘 Safi Guard • Complete Command Guide",
        "Prefix: **`!`** • Type any partial command (like `!ab` or `!un`) for matching suggestions.",
        color=0x00f5ff,
        target_user=ctx.author
    )

    owner_lines = [f"`{u}` — {d}" for u, d, role in COMMAND_USAGE.values() if role == "Owner"]
    staff_lines = [f"`{u}` — {d}" for u, d, role in COMMAND_USAGE.values() if role == "Staff"]
    pub_lines = [f"`{u}` — {d}" for u, d, role in COMMAND_USAGE.values() if role == "Public"]

    embed.add_field(name="👑 Server Owner Commands", value="\n".join(owner_lines), inline=False)
    embed.add_field(name="🛠️ Staff Moderation Commands", value="\n".join(staff_lines), inline=False)
    embed.add_field(name="🎮 AI, Games & Utility Commands", value="\n".join(pub_lines), inline=False)
    embed.add_field(
        name="🛡️ Active Auto-Mod Rules",
        value=(
            f"• **Anti-Nuke:** `{BAN_LIMIT}` bans/kicks in `{TIME_WINDOW}s` → Auto-Ban\n"
            "• **Hacking Links:** Delete + Instant Auto-Ban\n"
            "• **Abuse / Profanity:** Warn #1 → Warn #2 → Auto-Ban on #3\n"
            "• **Spam Flood:** Delete + **1 Hour Timeout**"
        ),
        inline=False
    )
    await ctx.send(embed=embed)

@bot.command(aliases=["info", "status"])
async def about(ctx):
    uptime_sec = int(time.time() - START_TIME)
    hours, rem = divmod(uptime_sec, 3600)
    minutes, seconds = divmod(rem, 60)

    embed = neon_embed(
        "⚡ Safi Guard • Neon AI Security Core",
        "24/7 anti-nuke protection, Gemini AI moderation & Q&A, 2-hour hard trivia levels, and staff tools.",
        color=0x00f5ff,
        target_user=ctx.author
    )
    embed.add_field(name="⏱️ Uptime", value=f"`{hours}h {minutes}m {seconds}s`", inline=True)
    embed.add_field(name="🏓 Ping", value=f"`{round(bot.latency * 1000)}ms`", inline=True)
    embed.add_field(name="🧠 AI Model", value=f"`{GEMINI_MODEL}`", inline=True)
    embed.add_field(name="📘 Full Guide", value="Type `!help` to view every command and usage example.", inline=False)
    embed.add_field(name="👨‍💻 Created By", value="**Safi_bluetick**", inline=False)
    await ctx.send(embed=embed)

# --- Staff Moderation Commands ---
@bot.command()
@commands.has_permissions(manage_messages=True)
async def clear(ctx, *args):
    if not args:
        await ctx.send("❌ Specify a message count. Example: `!clear 12`", delete_after=6)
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
    await ctx.send(
        embed=neon_embed("🧹 Messages Purged", f"Deleted **`{len(deleted)}`** message(s) by {ctx.author.mention}.", color=0x00f5ff, target_user=ctx.author),
        delete_after=6
    )
    await send_security_log(
        ctx.guild,
        "🧹 Messages Purged",
        f"**Channel:** {ctx.channel.mention}\n**Staff:** {ctx.author.mention}\n**Deleted:** `{len(deleted)}` messages",
        color=0x00f5ff,
        target_user=ctx.author
    )

@bot.command()
@commands.has_permissions(ban_members=True)
async def ban(ctx, member: discord.Member, *, reason="Violated server rules"):
    ok, diag = can_bot_moderate_member(ctx.guild, member)
    if not ok:
        await ctx.send(embed=neon_embed("❌ Cannot Ban Member", diag, color=0xef4444, target_user=member))
        return
    try:
        await member.ban(reason=f"{reason} | By {ctx.author} (Safi Guard)")
        embed = neon_embed("🔨 Member Banned", f"{member.mention} has been permanently banned.\n**Reason:** `{reason}`", color=0xef4444, target_user=member)
        await ctx.send(embed=embed)
        await send_security_log(
            ctx.guild,
            "🔨 Member Banned",
            f"**User:** {member.mention} (`{member.id}`)\n**Moderator:** {ctx.author.mention}\n**Reason:** `{reason}`",
            color=0xef4444,
            target_user=member
        )
    except discord.Forbidden:
        await ctx.send("❌ Missing `Ban Members` permission or role hierarchy.")

@bot.command()
@commands.has_permissions(ban_members=True)
async def unban(ctx, target: str, *, reason="Unbanned by staff"):
    try:
        bans = [entry async for entry in ctx.guild.bans()]
    except discord.Forbidden:
        await ctx.send(
            embed=neon_embed(
                "❌ Missing Permission",
                "I need **Ban Members** permission to view and remove bans.",
                color=0xef4444,
                target_user=ctx.author
            )
        )
        return

    matched_entry = None
    clean_target = target.strip().lstrip("<@!").rstrip(">").lower()

    for entry in bans:
        u = entry.user
        if str(u.id) == clean_target or u.name.lower() == clean_target or str(u).lower() == clean_target:
            matched_entry = entry
            break

    if not matched_entry:
        await ctx.send(
            embed=neon_embed(
                "🔍 Banned User Not Found",
                f"No banned user matching `{target}` was found.\nUse **`!bans`** to inspect banned users and IDs.",
                color=0xf59e0b,
                target_user=ctx.author
            )
        )
        return

    user_obj = matched_entry.user
    try:
        await ctx.guild.unban(user_obj, reason=f"{reason} | By {ctx.author} (Safi Guard)")
        embed = neon_embed(
            "🔓 Member Unbanned",
            f"**{user_obj}** (`{user_obj.id}`) has been unbanned.\n**Reason:** `{reason}`",
            color=0x34d399,
            target_user=user_obj
        )
        await ctx.send(embed=embed)
        await send_security_log(
            ctx.guild,
            "🔓 Member Unbanned",
            f"**User:** {user_obj} (`{user_obj.id}`)\n**Moderator:** {ctx.author.mention}\n**Reason:** `{reason}`",
            color=0x34d399,
            target_user=user_obj
        )
    except discord.Forbidden:
        await ctx.send("❌ Missing `Ban Members` permission or role hierarchy to unban this user.")

@bot.command(name="bans", aliases=["banlist", "banned"])
@commands.has_permissions(ban_members=True)
async def ban_list(ctx):
    try:
        bans = [entry async for entry in ctx.guild.bans()]
    except discord.Forbidden:
        await ctx.send(
            embed=neon_embed(
                "❌ Missing Permission",
                "I need **Ban Members** permission to read the ban list.",
                color=0xef4444,
                target_user=ctx.author
            )
        )
        return

    if not bans:
        await ctx.send(
            embed=neon_embed(
                "🛡️ Banned Users List",
                "There are currently **no banned users** in this server.",
                color=0x34d399,
                target_user=ctx.author
            )
        )
        return

    lines = []
    for idx, entry in enumerate(bans[:15], start=1):
        u = entry.user
        reason_txt = entry.reason or "No reason specified"
        if len(reason_txt) > 65:
            reason_txt = reason_txt[:62] + "..."
        lines.append(f"**{idx}.** `{u}` (`{u.id}`) — *{reason_txt}*")

    extra_note = f"\n\n*Showing first 15 of {len(bans)} banned users.*" if len(bans) > 15 else ""
    embed = neon_embed(
        f"🔨 Banned Users ({len(bans)})",
        "\n".join(lines) + extra_note + "\n\nUse **`!unban <ID or username>`** to lift a ban.",
        color=0xef4444,
        target_user=ctx.author
    )
    await ctx.send(embed=embed)

@bot.command()
@commands.has_permissions(kick_members=True)
async def kick(ctx, member: discord.Member, *, reason="Violated server rules"):
    ok, diag = can_bot_moderate_member(ctx.guild, member)
    if not ok:
        await ctx.send(embed=neon_embed("❌ Cannot Kick Member", diag, color=0xef4444, target_user=member))
        return
    try:
        await member.kick(reason=f"{reason} | By {ctx.author} (Safi Guard)")
        embed = neon_embed("👢 Member Kicked", f"{member.mention} has been kicked from the server.\n**Reason:** `{reason}`", color=0xf59e0b, target_user=member)
        await ctx.send(embed=embed)
        await send_security_log(
            ctx.guild,
            "👢 Member Kicked",
            f"**User:** {member.mention} (`{member.id}`)\n**Moderator:** {ctx.author.mention}\n**Reason:** `{reason}`",
            color=0xf59e0b,
            target_user=member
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
        await ctx.send(embed=neon_embed("❌ Cannot Timeout Member", diag, color=0xef4444, target_user=member))
        return
    try:
        until = discord.utils.utcnow() + datetime.timedelta(minutes=minutes)
        await member.timeout(until, reason=f"{reason} | By {ctx.author} (Safi Guard)")
        embed = neon_embed(
            "⏳ Member Timed Out",
            f"{member.mention} has been timed out for **`{minutes}` minute(s)**.\n**Reason:** `{reason}`",
            color=0xd946ef,
            target_user=member
        )
        await ctx.send(embed=embed)
        await send_security_log(
            ctx.guild,
            "⏳ Member Timed Out",
            f"**User:** {member.mention} (`{member.id}`)\n**Moderator:** {ctx.author.mention}\n**Duration:** `{minutes} min`\n**Reason:** `{reason}`",
            color=0xd946ef,
            target_user=member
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
    await ctx.send(embed=neon_embed("🔒 Channel Locked", f"{ctx.channel.mention} is now in security lockdown.", color=0xf59e0b, target_user=ctx.author))
    await send_security_log(ctx.guild, "🔒 Channel Lockdown", f"**Channel:** {ctx.channel.mention}\n**By:** {ctx.author.mention}", 0xf59e0b, target_user=ctx.author)

@bot.command()
@commands.has_permissions(manage_channels=True)
async def unlock(ctx):
    overwrite = ctx.channel.overwrites_for(ctx.guild.default_role)
    overwrite.send_messages = None
    await ctx.channel.set_permissions(ctx.guild.default_role, overwrite=overwrite)
    await ctx.send(embed=neon_embed("🔓 Channel Unlocked", f"Normal chat resumed in {ctx.channel.mention}.", color=0x10b981, target_user=ctx.author))
    await send_security_log(ctx.guild, "🔓 Channel Unlocked", f"**Channel:** {ctx.channel.mention}\n**By:** {ctx.author.mention}", 0x10b981, target_user=ctx.author)

# ==========================================================
#   7. SMART COMMAND AUTO-SUGGEST (!ab -> !about, etc.)
# ==========================================================
@bot.event
async def on_command_error(ctx, error):
    if isinstance(error, commands.CommandNotFound):
        raw_invoked = (ctx.invoked_with or "").lower().strip()
        if not raw_invoked:
            return

        all_names = list(COMMAND_USAGE.keys())
        prefix_matches = [name for name in all_names if name.startswith(raw_invoked)]
        fuzzy_matches = difflib.get_close_matches(raw_invoked, all_names, n=6, cutoff=0.35)
        suggestions = []
        for m in prefix_matches + fuzzy_matches:
            if m not in suggestions:
                suggestions.append(m)

        if suggestions:
            lines = [f"• `{COMMAND_USAGE[name][0]}` — {COMMAND_USAGE[name][1]}" for name in suggestions[:6]]
            embed = neon_embed(
                f"🔎 Matching Commands for `!{raw_invoked}`",
                "\n".join(lines) + "\n\n*Type `!help` to view the full command manual.*",
                color=0x00f5ff,
                target_user=ctx.author
            )
            await ctx.send(embed=embed, delete_after=15)
        else:
            embed = neon_embed(
                "❓ Unknown Command",
                f"`!{raw_invoked}` was not found. Type **`!help`** to see all available commands.",
                color=0xf59e0b,
                target_user=ctx.author
            )
            await ctx.send(embed=embed, delete_after=10)
    elif isinstance(error, commands.CheckFailure):
        return
    elif isinstance(error, commands.MissingPermissions):
        await ctx.send(embed=neon_embed("❌ Permission Denied", "Only staff members can run this command.", color=0xef4444, target_user=ctx.author))
    elif isinstance(error, commands.MemberNotFound):
        await ctx.send(embed=neon_embed("❌ Member Not Found", "Please mention a valid `@user`.", color=0xf59e0b, target_user=ctx.author))
    elif isinstance(error, commands.BadArgument):
        await ctx.send(embed=neon_embed("❌ Invalid Argument", "Check the command format using `!help`.", color=0xf59e0b, target_user=ctx.author))

# ==========================================================
#   8. STARTUP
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
