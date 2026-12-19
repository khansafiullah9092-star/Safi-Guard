import asyncio
import datetime
import difflib
import json
import os
import random
import re
import time
from collections import defaultdict
from threading import Thread

import discord
from discord.ext import commands, tasks
from flask import Flask
import requests

# ==========================================================
#   1. ANIMATED NEON 24/7 KEEP-ALIVE WEB DASHBOARD
# ==========================================================
app = Flask("")
START_TIME = time.time()

DASHBOARD_HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Safi Guard • Neon AI Core</title>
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
                linear-gradient(rgba(0, 245, 255, 0.08) 1px, transparent 1px),
                linear-gradient(90deg, rgba(217, 70, 239, 0.08) 1px, transparent 1px);
            background-size: 46px 46px;
            animation: gridScroll 20s linear infinite;
            z-index: 0;
        }
        @keyframes gridScroll { 0% { transform: translate(0, 0); } 100% { transform: translate(-46px, -46px); } }
        .neon-orb {
            position: fixed;
            border-radius: 50%;
            filter: blur(130px);
            opacity: 0.45;
            z-index: 0;
            animation: orbDrift 8s ease-in-out infinite alternate;
        }
        .orb-cyan { width: 380px; height: 380px; background: #00f5ff; top: 4%; left: 6%; }
        .orb-pink { width: 400px; height: 400px; background: #d946ef; bottom: 5%; right: 6%; animation-delay: 2s; }
        .orb-gold { width: 280px; height: 280px; background: #f59e0b; top: 52%; left: 45%; animation-delay: 4s; }
        @keyframes orbDrift { 0% { transform: translate(0, 0) scale(1); } 100% { transform: translate(28px, -30px) scale(1.16); } }
        .neon-card {
            position: relative;
            z-index: 2;
            width: 93%;
            max-width: 640px;
            padding: 2.8rem 2.2rem;
            border-radius: 32px;
            background: rgba(6, 10, 22, 0.82);
            backdrop-filter: blur(26px);
            border: 1.5px solid rgba(0, 245, 255, 0.6);
            box-shadow: 0 0 32px rgba(0, 245, 255, 0.28), 0 0 72px rgba(217, 70, 239, 0.22), 0 25px 80px rgba(0, 0, 0, 0.88);
            text-align: center;
            overflow: hidden;
            animation: cardNeonPulse 3.4s ease-in-out infinite alternate;
        }
        @keyframes cardNeonPulse { 0% { border-color: rgba(0, 245, 255, 0.55); } 100% { border-color: rgba(217, 70, 239, 0.85); } }
        .laser-sweep {
            position: absolute;
            left: -25%;
            width: 150%;
            height: 74px;
            background: linear-gradient(180deg, transparent, rgba(0, 245, 255, 0.24), rgba(217, 70, 239, 0.18), transparent);
            animation: laserMove 4.2s linear infinite;
            pointer-events: none;
        }
        @keyframes laserMove { 0% { top: -25%; } 100% { top: 120%; } }
        .neon-emblem {
            width: 96px;
            height: 96px;
            margin: 0 auto 1.25rem;
            border-radius: 28px;
            display: flex;
            align-items: center;
            justify-content: center;
            background: rgba(0, 245, 255, 0.1);
            border: 1.5px solid #00f5ff;
            box-shadow: 0 0 24px rgba(0, 245, 255, 0.7), inset 0 0 22px rgba(217, 70, 239, 0.45);
            animation: emblemHover 2.6s ease-in-out infinite;
        }
        .neon-emblem span { font-size: 2.8rem; }
        @keyframes emblemHover { 0%, 100% { transform: translateY(0) scale(1); } 50% { transform: translateY(-8px) scale(1.07); } }
        .neon-title {
            font-size: 2.3rem;
            font-weight: 900;
            letter-spacing: 2.4px;
            background: linear-gradient(90deg, #00f5ff, #e879f9, #fbbf24, #34d399, #00f5ff);
            background-size: 300% auto;
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            animation: neonFlow 5s linear infinite;
        }
        @keyframes neonFlow { 0% { background-position: 0% center; } 100% { background-position: 300% center; } }
        .subtext { margin-top: 0.45rem; font-size: 0.95rem; color: #94a3b8; }
        .online-tag {
            display: inline-flex;
            align-items: center;
            gap: 9px;
            margin-top: 1.1rem;
            padding: 7px 22px;
            border-radius: 999px;
            background: rgba(16, 185, 129, 0.16);
            border: 1.5px solid #34d399;
            color: #6ee7b7;
            font-size: 0.8rem;
            font-weight: 800;
            letter-spacing: 1px;
        }
        .neon-dot {
            width: 9px;
            height: 9px;
            border-radius: 50%;
            background: #34d399;
            box-shadow: 0 0 12px #34d399;
            animation: dotGlow 1.15s infinite;
        }
        @keyframes dotGlow { 0%, 100% { transform: scale(1); opacity: 1; } 50% { transform: scale(1.5); opacity: 0.4; } }
        .stats-row { display: grid; grid-template-columns: repeat(4, 1fr); gap: 12px; margin-top: 1.7rem; }
        .stat-box { background: rgba(3, 7, 18, 0.85); border: 1px solid rgba(0, 245, 255, 0.3); border-radius: 18px; padding: 14px 6px; }
        .stat-k { font-size: 0.64rem; text-transform: uppercase; letter-spacing: 0.8px; color: #94a3b8; }
        .stat-v { margin-top: 6px; font-size: 0.94rem; font-weight: 800; }
        .footer-bar { margin-top: 1.8rem; padding-top: 1.2rem; border-top: 1px solid rgba(148, 163, 184, 0.18); font-size: 0.88rem; color: #cbd5e1; }
        .neon-creator { color: #00f5ff; font-weight: 800; }
        @media (max-width: 520px) { .stats-row { grid-template-columns: repeat(2, 1fr); } }
    </style>
</head>
<body>
    <div class="neon-grid"></div>
    <div class="neon-orb orb-cyan"></div>
    <div class="neon-orb orb-pink"></div>
    <div class="neon-orb orb-gold"></div>
    <div class="neon-card">
        <div class="laser-sweep"></div>
        <div class="neon-emblem"><span>🛡️</span></div>
        <div class="neon-title">SAFI GUARD</div>
        <p class="subtext">AI Gaming Trivia • Neon Role Shop • Daily +50 Coins • Smart Guard</p>
        <div class="online-tag"><span class="neon-dot"></span> NEON CORE ONLINE</div>
        <div class="stats-row">
            <div class="stat-box"><div class="stat-k">Per Msg</div><div class="stat-v" style="color:#fbbf24;">+20 Coins</div></div>
            <div class="stat-box"><div class="stat-k">Daily 24H</div><div class="stat-v" style="color:#34d399;">+50 Coins</div></div>
            <div class="stat-box"><div class="stat-k">AI Trivia</div><div class="stat-v" style="color:#00f5ff;">Gaming 2H</div></div>
            <div class="stat-box"><div class="stat-k">Uptime</div><div class="stat-v" id="uptime" style="color:#e879f9;">00:00:00</div></div>
        </div>
        <div class="footer-bar">Engineered with precision by <span class="neon-creator">Safi Guard</span> ⚡</div>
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


@app.route("/")
def home():
    return DASHBOARD_HTML


def run_web():
    port = int(os.getenv("PORT", 8080))
    app.run(host="0.0.0.0", port=port, debug=False, use_reloader=False)


def keep_alive():
    Thread(target=run_web, daemon=True).start()


# ==========================================================
#   2. PERSISTENT STATE STORAGE (JSON)
# ==========================================================
DATA_FILE = os.getenv("DATA_FILE", "safi_guard_data.json").strip()

guild_gemini_keys: dict[int, str] = {}
security_log_channels: dict[int, int] = {}
lvlup_channels: dict[int, int] = {}
question_channels: set[int] = set()
asked_questions_history: dict[int, list[str]] = defaultdict(list)
user_levels: dict[tuple[int, int], int] = defaultdict(lambda: 1)
wallet_balances: dict[tuple[int, int], int] = {}
last_daily_bonus: dict[tuple[int, int], float] = {}
custom_shop_roles: dict[int, list[dict]] = defaultdict(list)
active_questions: dict[int, dict] = {}
msg_coin_cooldown: dict[tuple[int, int], float] = {}
nuke_tracker: dict[int, list[float]] = defaultdict(list)
spam_tracker: dict[int, list[float]] = defaultdict(list)


def save_persistent_data():
    payload = {
        "gemini_keys": {str(k): v for k, v in guild_gemini_keys.items()},
        "security_logs": {str(k): v for k, v in security_log_channels.items()},
        "lvlup_channels": {str(k): v for k, v in lvlup_channels.items()},
        "question_channels": list(question_channels),
        "asked_questions": {str(k): v[-30:] for k, v in asked_questions_history.items()},
        "levels": {f"{g}:{u}": l for (g, u), l in user_levels.items()},
        "wallets": {f"{g}:{u}": b for (g, u), b in wallet_balances.items()},
        "daily_bonus": {f"{g}:{u}": ts for (g, u), ts in last_daily_bonus.items()},
        "custom_shop_roles": {str(k): v for k, v in custom_shop_roles.items()},
    }
    try:
        with open(DATA_FILE, "w", encoding="utf-8") as f:
            json.dump(payload, f, indent=2)
    except Exception as exc:
        print(f"⚠️ Failed saving data: {exc}")


def load_persistent_data():
    if not os.path.exists(DATA_FILE):
        return
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
        for k, v in data.get("gemini_keys", {}).items():
            guild_gemini_keys[int(k)] = v
        for k, v in data.get("security_logs", {}).items():
            security_log_channels[int(k)] = int(v)
        for k, v in data.get("lvlup_channels", {}).items():
            lvlup_channels[int(k)] = int(v)
        for cid in data.get("question_channels", []):
            question_channels.add(int(cid))
        for k, v in data.get("asked_questions", {}).items():
            asked_questions_history[int(k)] = list(v)
        for pair, lvl in data.get("levels", {}).items():
            g_str, u_str = pair.split(":", 1)
            user_levels[(int(g_str), int(u_str))] = int(lvl)
        for pair, bal in data.get("wallets", {}).items():
            g_str, u_str = pair.split(":", 1)
            wallet_balances[(int(g_str), int(u_str))] = int(bal)
        for pair, ts in data.get("daily_bonus", {}).items():
            g_str, u_str = pair.split(":", 1)
            last_daily_bonus[(int(g_str), int(u_str))] = float(ts)
        for k, v in data.get("custom_shop_roles", {}).items():
            custom_shop_roles[int(k)] = list(v)
    except Exception as exc:
        print(f"⚠️ Failed loading data: {exc}")


# ==========================================================
#   3. GEMINI API CLIENT (NON-BLOCKING THREAD SAFE)
# ==========================================================
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite").strip()
RETIRED_MODELS = {"gemini-2.0-flash", "gemini-2.5-flash-lite"}


def get_guild_api_key(guild_id: int | None) -> str:
    if guild_id and guild_id in guild_gemini_keys and guild_gemini_keys[guild_id]:
        return guild_gemini_keys[guild_id]
    return os.getenv("GEMINI_API_KEY", "").strip()


def _call_gemini_sync(
    prompt: str,
    system_instruction: str = "",
    json_mode: bool = False,
    guild_id: int | None = None,
    return_error: bool = False,
    temperature: float = 0.75,
):
    api_key = get_guild_api_key(guild_id)
    if not api_key:
        return (None, "Gemini API key not set. Run `!api <KEY>`.") if return_error else None

    models_to_try = []
    for m in [GEMINI_MODEL, "gemini-3.5-flash-lite", "gemini-3.8-flash"]:
        clean_m = m.strip().removeprefix("models/")
        if clean_m and clean_m not in RETIRED_MODELS and clean_m not in models_to_try:
            models_to_try.append(clean_m)

    payload = {
        "contents": [{"role": "user", "parts": [{"text": prompt}]}],
        "generationConfig": {
            "temperature": min(temperature, 0.3) if json_mode else temperature,
            "maxOutputTokens": 350 if json_mode else 700,
        },
    }
    if system_instruction:
        payload["systemInstruction"] = {"parts": [{"text": system_instruction}]}
    if json_mode:
        payload["generationConfig"]["responseMimeType"] = "application/json"

    headers = {"Content-Type": "application/json", "x-goog-api-key": api_key}
    last_err = "Unknown Gemini error"

    for model_name in models_to_try:
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{model_name}:generateContent"
        try:
            resp = requests.post(url, headers=headers, json=payload, timeout=15)
            if resp.status_code == 200:
                candidates = resp.json().get("candidates", [])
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
        except Exception as exc:
            last_err = f"Network error ({model_name}): {exc}"

    return (None, last_err) if return_error else None


async def call_gemini_async(*args, **kwargs):
    return await asyncio.to_thread(_call_gemini_sync, *args, **kwargs)


async def gemini_generate_gaming_question(guild_id: int, recent_questions: list[str]):
    topic = random.choice(["Minecraft", "Vectaria.io", "Famous Gaming YouTubers & Streamers"])
    avoid_block = "\n".join(f"- {q}" for q in recent_questions[-15:]) if recent_questions else "None yet."

    prompt = (
        f"Create ONE fresh, interesting, challenging trivia question about: {topic}.\n"
        f"Do NOT repeat or paraphrase any of these previously asked questions:\n{avoid_block}\n\n"
        "Return strictly JSON with keys:\n"
        "- 'category': short label (e.g., 'Minecraft', 'Vectaria.io', 'Game Streamers')\n"
        "- 'question': the question text\n"
        "- 'answer': concise factual answer (1 to 3 words ideal)"
    )
    raw = await call_gemini_async(
        prompt,
        system_instruction="You are an expert gaming trivia host specializing in Minecraft, Vectaria.io, and gaming streamers.",
        json_mode=True,
        guild_id=guild_id,
        temperature=0.85,
    )
    if raw:
        try:
            cleaned = re.sub(r"^```(?:json)?\s*|\s*```$", "", raw.strip(), flags=re.IGNORECASE)
            parsed = json.loads(cleaned)
            q = str(parsed.get("question", "")).strip()
            a = str(parsed.get("answer", "")).strip()
            c = str(parsed.get("category", topic)).strip()
            if q and a:
                return q, a, c
        except Exception:
            pass
    return None, None, None


def _normalize_text(text: str) -> str:
    return re.sub(r"[^a-z0-9\s]", "", text.lower()).strip()


def local_answer_match(expected: str, guess: str) -> bool:
    exp_n = _normalize_text(expected)
    gus_n = _normalize_text(guess)
    if not exp_n or not gus_n:
        return False
    if exp_n == gus_n:
        return True
    if len(exp_n) >= 3 and re.search(rf"\b{re.escape(exp_n)}\b", gus_n):
        return True
    if difflib.SequenceMatcher(None, exp_n, gus_n).ratio() >= 0.86:
        return True
    return False


async def gemini_judge_answer(question: str, expected_answer: str, user_guess: str, guild_id: int) -> tuple[bool, str]:
    # Fast exact/fuzzy match first so obvious right answers always work immediately
    if local_answer_match(expected_answer, user_guess):
        return True, f"Exact match with **{expected_answer}**!"

    prompt = (
        f"Trivia Question: {question}\n"
        f"Reference Correct Answer: {expected_answer}\n"
        f"Player's Guess: {user_guess}\n\n"
        "Strictly judge whether the player's guess is factually CORRECT.\n"
        "Minor spelling typos are okay only if the intent clearly matches.\n"
        "Return strictly JSON with keys 'correct' (boolean true or false) and 'reason' (short 1-line explanation)."
    )
    raw = await call_gemini_async(
        prompt,
        system_instruction="You are a strict, fair gaming trivia judge.",
        json_mode=True,
        guild_id=guild_id,
        temperature=0.1,
    )
    if raw:
        try:
            cleaned = re.sub(r"^```(?:json)?\s*|\s*```$", "", raw.strip(), flags=re.IGNORECASE)
            parsed = json.loads(cleaned)
            is_ok = bool(parsed.get("correct", False))
            reason = str(parsed.get("reason", "")).strip()[:160]
            return is_ok, reason
        except Exception as exc:
            return False, f"Could not parse AI verdict ({exc})."
    return False, "AI judge unavailable right now."


# ==========================================================
#   4. BOT CONFIG, WALLET SYSTEM & VECTARIA ROLE SHOP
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
SPAM_TIMEOUT_SECONDS = 3600
EVERYONE_TIMEOUT_SECONDS = 3600
QUESTION_INTERVAL_SECONDS = 7200  # 2 Hours

COINS_PER_MESSAGE = 20
DAILY_BONUS_COINS = 50
DAILY_BONUS_SECONDS = 86400  # 24 Hours
OWNER_START_COINS = 8_000_000_000  # 8 Billion Coins
CUSTOM_ROLE_PRICE = 18_000
DEFAULT_ADDED_ROLE_PRICE = 1000

env_log_id = os.getenv("LOG_CHANNEL_ID", "0").strip()
DEFAULT_LOG_CHANNEL_ID = int(env_log_id) if env_log_id.isdigit() else 0

BASE_ROLE_SHOP_ITEMS = [
    {"id": "rookie",   "name": "✦ ᴠᴇᴄᴛᴀʀɪᴀ ʀᴏᴏᴋɪᴇ",  "price": 400,               "color": 0x38bdf8, "emoji": "✦"},
    {"id": "builder",  "name": "◈ ʙʟᴏᴄᴋ ʙᴜɪʟᴅᴇʀ",    "price": 900,               "color": 0x34d399, "emoji": "◈"},
    {"id": "pvp",      "name": "⚔ ᴘᴠᴘ ᴄʜᴀʟʟᴇɴɢᴇʀ",   "price": 1800,              "color": 0xf97316, "emoji": "⚔"},
    {"id": "redstone", "name": "❖ ʀᴇᴅꜱᴛᴏɴᴇ ᴡɪᴢᴀʀᴅ",  "price": 3500,              "color": 0xef4444, "emoji": "❖"},
    {"id": "elite",    "name": "♛ ꜱᴇʀᴠᴇʀ ᴇʟɪᴛᴇ",     "price": 6500,              "color": 0xa855f7, "emoji": "♛"},
    {"id": "legend",   "name": "★ ᴀᴜʀᴀ ʟᴇɢᴇɴᴅ",      "price": 11000,             "color": 0xfbbf24, "emoji": "★"},
    {"id": "custom",   "name": "👑 ᴄᴜꜱᴛᴏᴍ ʀᴏʟᴇ",     "price": CUSTOM_ROLE_PRICE, "color": 0x00f5ff, "emoji": "👑"},
]

COMMAND_USAGE = {
    "about": ("!about", "Show bot uptime, latency, AI model, and status.", "Public"),
    "help": ("!help", "Display the full command manual.", "Public"),
    "ai": ("!ai <question>", "Ask Gemini AI anything.", "Public"),
    "ttt": ("!ttt [@user]", "Play Neon Tic-Tac-Toe vs AI or a friend.", "Public"),
    "profile": ("!profile [@user]", "View avatar, coins, and level.", "Public"),
    "wallet": ("!wallet [@user]", "Check wallet coin balance.", "Public"),
    "leaderboard": ("!leaderboard", "Show top coin wallets & levels.", "Public"),
    "send": ("!send @user <amount>", "Transfer coins from Owner's balance to a player.", "Owner"),
    "add_role": ("!add_role <Role name> <color code>", "Create & add a role to the shop & server.", "Owner"),
    "shop_active": ("!shop_active", "Activate the Neon Vectaria Role Shop in this channel.", "Owner"),
    "clear": ("!clear <amount>", "Bulk-delete 1–100 messages.", "Staff"),
    "ban": ("!ban @user [reason]", "Ban a member from the server.", "Staff"),
    "unban": ("!unban <id_or_name> [reason]", "Unban a user by ID or username.", "Staff"),
    "bans": ("!bans", "View banned users list with IDs and reasons.", "Staff"),
    "kick": ("!kick @user [reason]", "Kick a member from the server.", "Staff"),
    "timeout": ("!timeout @user [minutes] [reason]", "Timeout a member (default 60 min).", "Staff"),
    "lockdown": ("!lockdown", "Lock current channel for @everyone.", "Staff"),
    "unlock": ("!unlock", "Unlock current channel for @everyone.", "Staff"),
    "api": ("!api <API_KEY>", "Connect the Gemini API key.", "Owner"),
    "security": ("!security", "Set exclusive Security Logs channel.", "Owner"),
    "lvlup": ("!lvlup", "Set channel for level-up alerts.", "Owner"),
    "question_bot": ("!question_bot", "Start 2-hour AI Gaming Trivia in this channel.", "Owner"),
}

PRESENCES = [
    discord.Activity(type=discord.ActivityType.watching, name="⚡ Safi Guard • !shop_active | !help"),
    discord.Activity(type=discord.ActivityType.playing, name="🎮 Minecraft • Vectaria.io Trivia"),
    discord.Activity(type=discord.ActivityType.listening, name="🎁 Daily +50 • +20/Msg Coins"),
]


def get_shop_items(guild_id: int) -> list[dict]:
    return BASE_ROLE_SHOP_ITEMS + custom_shop_roles.get(guild_id, [])


def is_owner_or_staff(member: discord.Member, guild: discord.Guild) -> bool:
    if not member or not guild:
        return False
    if member.id == guild.owner_id:
        return True
    perms = member.guild_permissions
    return any([
        perms.administrator,
        perms.manage_messages,
        perms.kick_members,
        perms.ban_members,
        perms.moderate_members,
        perms.manage_guild,
    ])


async def is_replying_to_owner_or_staff(message: discord.Message) -> bool:
    if not message.reference or not message.guild:
        return False
    ref_msg = message.reference.resolved
    if ref_msg is None and message.reference.message_id:
        try:
            ref_msg = await message.channel.fetch_message(message.reference.message_id)
        except Exception:
            return False
    if not ref_msg or not ref_msg.author:
        return False
    target_member = (
        ref_msg.author
        if isinstance(ref_msg.author, discord.Member)
        else message.guild.get_member(ref_msg.author.id)
    )
    if not target_member:
        return False
    return is_owner_or_staff(target_member, message.guild)


def get_balance(guild: discord.Guild, user_id: int) -> int:
    key = (guild.id, user_id)
    if key not in wallet_balances:
        wallet_balances[key] = OWNER_START_COINS if user_id == guild.owner_id else 0
        save_persistent_data()
    return wallet_balances[key]


def add_coins(guild: discord.Guild, user_id: int, amount: int, persist: bool = False):
    wallet_balances[(guild.id, user_id)] = max(0, get_balance(guild, user_id) + amount)
    if persist:
        save_persistent_data()


def format_coins(n: int) -> str:
    return f"{n:,}"


def neon_embed(title: str, description: str = "", color: int = 0x00F5FF, target_user=None) -> discord.Embed:
    embed = discord.Embed(
        title=title,
        description=description,
        color=color,
        timestamp=datetime.datetime.now(datetime.timezone.utc),
    )
    if target_user is not None:
        embed.set_thumbnail(url=target_user.display_avatar.url)
        embed.set_author(name=f"{target_user.display_name}", icon_url=target_user.display_avatar.url)
    embed.set_footer(text="⚡ SAFI GUARD NEON CORE • AI Trivia • Shop • Daily Rewards")
    return embed


def get_security_channel(guild: discord.Guild):
    if not guild:
        return None
    cid = security_log_channels.get(guild.id, DEFAULT_LOG_CHANNEL_ID)
    return guild.get_channel(cid) if cid else None


async def send_security_log(guild: discord.Guild, title: str, desc: str, color: int = 0x00F5FF, target_user=None):
    ch = get_security_channel(guild)
    if ch:
        try:
            await ch.send(embed=neon_embed(title, desc, color=color, target_user=target_user))
        except discord.Forbidden:
            pass


async def send_levelup_notification(guild: discord.Guild, member: discord.Member, new_level: int, fallback_channel=None):
    target_ch = (
        guild.get_channel(lvlup_channels[guild.id])
        if (guild and guild.id in lvlup_channels)
        else fallback_channel
    )
    if target_ch:
        embed = neon_embed(
            "⚡ LEVEL UP UNLOCKED!",
            f"╭───────────────────────╮\n"
            f"🎉 {member.mention} crushed the AI Trivia!\n"
            f"╰───────────────────────╯",
            color=0x34D399,
            target_user=member,
        )
        embed.add_field(name="👤 Player", value=member.mention, inline=True)
        embed.add_field(name="🌟 New Level", value=f"**`Level {new_level}`**", inline=True)
        embed.add_field(name="🪙 Bonus Coins", value="**`+150 Coins`**", inline=True)
        try:
            await target_ch.send(embed=embed)
        except discord.Forbidden:
            pass


async def post_hard_question(channel: discord.TextChannel):
    guild_id = channel.guild.id if channel.guild else None
    if not get_guild_api_key(guild_id):
        await channel.send(
            embed=neon_embed(
                "⚠️ Gemini API Required for Trivia",
                "Server owner must run **`!api <KEY>`** so AI can generate unique Minecraft, Vectaria.io & Game Streamer questions.",
                color=0xF59E0B,
            )
        )
        return

    recent = asked_questions_history[guild_id]
    q_text, ans_text, category = await gemini_generate_gaming_question(guild_id, recent)
    if not q_text or not ans_text:
        await channel.send("⚠️ AI could not generate a trivia question right now. Try `!question_bot` again.")
        return

    asked_questions_history[guild_id].append(q_text)
    if len(asked_questions_history[guild_id]) > 40:
        asked_questions_history[guild_id].pop(0)
    save_persistent_data()

    embed = neon_embed(
        f"🎮 AI GAMING TRIVIA • {category.upper()}",
        f"┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓\n"
        f"**{q_text}**\n"
        f"┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛\n\n"
        f"💬 *Type your answer directly in chat!*\n"
        f"🏆 **Reward:** `Level +1` & **`+150 Coins`**",
        color=0xD946EF,
    )
    embed.add_field(name="⏱️ Interval", value="`Every 2 Hours`", inline=True)
    embed.add_field(name="🧠 Judge", value="`Exact + Gemini AI`", inline=True)
    embed.add_field(name="📌 Status", value="`OPEN`", inline=True)
    q_msg = await channel.send(embed=embed)

    active_questions[channel.id] = {
        "message_id": q_msg.id,
        "question": q_text,
        "answer": ans_text,
        "category": category,
        "solved": False,
    }


# ==========================================================
#   5. INTERACTIVE ROLE SHOP UI & CUSTOM ROLE MODAL
# ==========================================================
class CustomRoleModal(discord.ui.Modal, title="👑 Create Your Custom Role"):
    role_name = discord.ui.TextInput(
        label="Custom Role Name",
        placeholder="e.g., ✦ ꜱʜᴀᴅᴏᴡ ᴋɪɴɢ",
        max_length=32,
        required=True,
    )
    hex_color = discord.ui.TextInput(
        label="Hex Color Code (Optional)",
        placeholder="#00f5ff",
        default="#00f5ff",
        max_length=7,
        required=False,
    )

    async def on_submit(self, interaction: discord.Interaction):
        guild = interaction.guild
        buyer = interaction.user
        bal = get_balance(guild, buyer.id)

        if bal < CUSTOM_ROLE_PRICE:
            await interaction.response.send_message(
                f"❌ Not enough coins! You need **`{format_coins(CUSTOM_ROLE_PRICE)}`** coins (Balance: `{format_coins(bal)}`).",
                ephemeral=True,
            )
            return

        color_str = (self.hex_color.value or "#00f5ff").strip().lstrip("#")
        try:
            color_int = int(color_str, 16)
            if not (0 <= color_int <= 0xFFFFFF):
                color_int = 0x00F5FF
        except ValueError:
            color_int = 0x00F5FF

        clean_name = self.role_name.value.strip()
        try:
            new_role = await guild.create_role(
                name=clean_name,
                color=discord.Color(color_int),
                reason=f"Custom Role purchased by {buyer} for {CUSTOM_ROLE_PRICE} coins | Safi Guard",
            )
            await buyer.add_roles(new_role, reason="Custom Role Shop Purchase")

            add_coins(guild, buyer.id, -CUSTOM_ROLE_PRICE, persist=False)
            add_coins(guild, guild.owner_id, CUSTOM_ROLE_PRICE, persist=True)

            embed = neon_embed(
                "👑 Custom Role Created & Equipped!",
                f"{buyer.mention} purchased **{new_role.mention}** for **`{format_coins(CUSTOM_ROLE_PRICE)}` coins**!\n"
                f"**Remaining Balance:** `{format_coins(get_balance(guild, buyer.id))}` coins",
                color=color_int,
                target_user=buyer,
            )
            await interaction.response.send_message(embed=embed)
            await send_security_log(
                guild,
                "🛒 Custom Role Purchased",
                f"**Buyer:** {buyer.mention} (`{buyer.id}`)\n**Role:** {new_role.mention} (`{clean_name}`)\n"
                f"**Price:** `{format_coins(CUSTOM_ROLE_PRICE)}` coins → Sent to Server Owner",
                color=color_int,
                target_user=buyer,
            )
        except discord.Forbidden:
            await interaction.response.send_message(
                "❌ Missing `Manage Roles` permission or bot role hierarchy is too low.",
                ephemeral=True,
            )


class RoleShopButton(discord.ui.Button):
    def __init__(self, item: dict):
        style = discord.ButtonStyle.success if item["id"] == "custom" else discord.ButtonStyle.primary
        short_label = f"{item['emoji']} {item['price']:,}"
        super().__init__(
            label=short_label[:80],
            style=style,
            custom_id=f"shop_buy_{item['id']}",
        )
        self.item = item

    async def callback(self, interaction: discord.Interaction):
        guild = interaction.guild
        buyer = interaction.user
        item = self.item
        price = item["price"]

        if item["id"] == "custom":
            if get_balance(guild, buyer.id) < price:
                await interaction.response.send_message(
                    f"❌ You need **`{format_coins(price)}` coins** for a Custom Role! Your balance: **`{format_coins(get_balance(guild, buyer.id))}`**.",
                    ephemeral=True,
                )
                return
            await interaction.response.send_modal(CustomRoleModal())
            return

        bal = get_balance(guild, buyer.id)
        if bal < price:
            await interaction.response.send_message(
                f"❌ Not enough coins! **{item['name']}** costs **`{format_coins(price)}` coins**, and you have **`{format_coins(bal)}`**.",
                ephemeral=True,
            )
            return

        role = discord.utils.get(guild.roles, name=item["name"])
        try:
            if not role:
                role = await guild.create_role(
                    name=item["name"],
                    color=discord.Color(item["color"]),
                    reason="Vectaria Gamer Role Shop | Safi Guard",
                )
            if role in buyer.roles:
                await interaction.response.send_message(
                    f"ℹ️ You already own **{role.name}**!",
                    ephemeral=True,
                )
                return

            await buyer.add_roles(role, reason=f"Purchased for {price} coins in Safi Guard Shop")
            add_coins(guild, buyer.id, -price, persist=False)
            add_coins(guild, guild.owner_id, price, persist=True)

            embed = neon_embed(
                "🛍️ Role Purchased Successfully!",
                f"{buyer.mention} unlocked {role.mention}!\n"
                f"**Paid:** `{format_coins(price)}` coins → Credited to Server Owner\n"
                f"**Remaining Balance:** `{format_coins(get_balance(guild, buyer.id))}` coins",
                color=item["color"],
                target_user=buyer,
            )
            await interaction.response.send_message(embed=embed)
            await send_security_log(
                guild,
                "🛒 Role Shop Purchase",
                f"**Buyer:** {buyer.mention} (`{buyer.id}`)\n**Role:** {role.mention}\n"
                f"**Price:** `{format_coins(price)}` coins → Transferred to Owner",
                color=item["color"],
                target_user=buyer,
            )
        except discord.Forbidden:
            await interaction.response.send_message(
                "❌ Missing `Manage Roles` permission or role hierarchy error.",
                ephemeral=True,
            )


class RoleShopView(discord.ui.View):
    def __init__(self, guild_id: int | None = None):
        super().__init__(timeout=None)
        items = get_shop_items(guild_id) if guild_id else BASE_ROLE_SHOP_ITEMS
        for item in items[:25]:
            self.add_item(RoleShopButton(item))


# ==========================================================
#   6. BACKGROUND LOOPS & READY EVENT
# ==========================================================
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


@tasks.loop(seconds=60)
async def periodic_save():
    save_persistent_data()


@scheduled_hard_questions.before_loop
async def before_questions():
    await bot.wait_until_ready()


@periodic_save.before_loop
async def before_save():
    await bot.wait_until_ready()


@bot.event
async def on_ready():
    load_persistent_data()
    bot.add_view(RoleShopView())
    print("==============================================")
    print("   🛡️ SAFI GUARD NEON AI IS NOW ONLINE")
    print(f"   🤖 Bot Account : {bot.user}")
    print("==============================================")
    if not cycle_presence.is_running():
        cycle_presence.start()
    if not scheduled_hard_questions.is_running():
        scheduled_hard_questions.start()
    if not periodic_save.is_running():
        periodic_save.start()


# ==========================================================
#   7. MODERATION, ANTI-NUKE, SPAM & @EVERYONE TIMEOUT
# ==========================================================
def can_bot_moderate_member(guild: discord.Guild, target: discord.Member) -> tuple[bool, str]:
    me = guild.me
    if not me:
        return False, "Bot context unavailable."
    if target.id == guild.owner_id:
        return False, "Cannot moderate the server owner."
    if target.id == me.id:
        return False, "Cannot moderate myself."
    if me.top_role <= target.top_role:
        return False, f"Move **SAFI GUARD** above **{target.top_role.name}** in *Server Settings → Roles*."
    return True, "OK"


async def process_nuke_action(guild, actor, action_type):
    if not actor or actor.id in (guild.owner_id, bot.user.id):
        return
    now = time.time()
    nuke_tracker[actor.id] = [t for t in nuke_tracker[actor.id] if now - t < TIME_WINDOW]
    nuke_tracker[actor.id].append(now)
    if len(nuke_tracker[actor.id]) >= BAN_LIMIT:
        try:
            await guild.ban(actor, reason=f"Anti-Nuke: {BAN_LIMIT}+ {action_type}s in {TIME_WINDOW}s")
            await send_security_log(
                guild,
                "🚨 ANTI-NUKE AUTO-BAN",
                f"**User:** {actor.mention} (`{actor.id}`)\n**Trigger:** `{len(nuke_tracker[actor.id])}` {action_type}s in `{TIME_WINDOW}s`",
                color=0xEF4444,
                target_user=actor,
            )
            nuke_tracker[actor.id].clear()
        except discord.Forbidden:
            await send_security_log(
                guild,
                "⚠️ ANTI-NUKE PERMISSION ALERT",
                f"Cannot ban {actor.mention} due to role hierarchy.",
                0xF59E0B,
                actor,
            )


@bot.event
async def on_member_ban(guild, user):
    async for entry in guild.audit_logs(limit=1, action=discord.AuditLogAction.ban):
        if entry.target and entry.target.id == user.id:
            await process_nuke_action(guild, entry.user, "ban")
            break


@bot.event
async def on_member_remove(member):
    async for entry in member.guild.audit_logs(limit=1, action=discord.AuditLogAction.kick):
        if (
            entry.target
            and entry.target.id == member.id
            and (datetime.datetime.now(datetime.timezone.utc) - entry.created_at).total_seconds() < 6
        ):
            await process_nuke_action(member.guild, entry.user, "kick")
            break


async def timeout_member(message: discord.Message, member: discord.Member, duration_seconds: int, reason: str, title: str):
    try:
        await message.delete()
    except discord.Forbidden:
        pass
    ok, diag = can_bot_moderate_member(message.guild, member)
    if not ok:
        await send_security_log(message.guild, "⚠️ TIMEOUT SKIPPED", f"{member.mention}: {diag}", 0xF59E0B, member)
        return
    try:
        mins = max(1, duration_seconds // 60)
        until = discord.utils.utcnow() + datetime.timedelta(seconds=duration_seconds)
        await member.timeout(until, reason=f"Safi Guard: {reason}")
        await message.channel.send(
            embed=neon_embed(
                title,
                f"{member.mention} received a **`{mins}` minute** timeout.\n**Reason:** `{reason}`",
                color=0xD946EF,
                target_user=member,
            )
        )
        await send_security_log(
            message.guild,
            title,
            f"**User:** {member.mention} (`{member.id}`)\n**Channel:** {message.channel.mention}\n**Duration:** `{mins}m`\n**Reason:** `{reason}`",
            color=0xD946EF,
            target_user=member,
        )
    except discord.Forbidden:
        await send_security_log(message.guild, "⚠️ MISSING TIMEOUT PERMISSION", f"Cannot timeout {member.mention}.", 0xF59E0B, member)


# ==========================================================
#   8. MESSAGE LISTENER (+20 COINS, +50 DAILY 24H, AI TRIVIA)
# ==========================================================
@bot.event
async def on_message(message):
    if message.author.bot or not message.guild:
        return

    member = message.author
    content = (message.content or "").strip()

    if not content:
        return

    now = time.time()
    ckey = (message.guild.id, member.id)

    # 1) Daily 24-Hour Active Bonus (+50 Coins)
    last_ts = last_daily_bonus.get(ckey, 0.0)
    if now - last_ts >= DAILY_BONUS_SECONDS:
        last_daily_bonus[ckey] = now
        add_coins(message.guild, member.id, DAILY_BONUS_COINS, persist=True)
        try:
            daily_embed = neon_embed(
                "🎁 DAILY 24H BONUS CLAIMED!",
                f"{member.mention} earned **`+{DAILY_BONUS_COINS} Coins`** for staying active today!\n"
                f"**New Balance:** **`{format_coins(get_balance(message.guild, member.id))}` Coins**",
                color=0x34D399,
                target_user=member,
            )
            await message.channel.send(embed=daily_embed, delete_after=12)
        except discord.Forbidden:
            pass

    # 2) Award +20 coins per active message (non-command, 2s cooldown)
    if not content.startswith("!"):
        if now - msg_coin_cooldown.get(ckey, 0) >= 2.0:
            add_coins(message.guild, member.id, COINS_PER_MESSAGE, persist=False)
            msg_coin_cooldown[ckey] = now

    # 3) Trivia Answer Judging (Exact/Fuzzy + Gemini AI)
    q_state = active_questions.get(message.channel.id)
    if q_state and not q_state["solved"] and not content.startswith("!"):
        is_correct, judge_reason = await gemini_judge_answer(
            q_state["question"], q_state["answer"], content, message.guild.id
        )
        if is_correct:
            q_state["solved"] = True
            try:
                q_msg = await message.channel.fetch_message(q_state["message_id"])
                solved_embed = neon_embed(
                    f"✅ SOLVED • {q_state['category'].upper()}",
                    f"**Question:** {q_state['question']}\n"
                    f"**Answer:** `{q_state['answer']}`\n"
                    f"**Winner:** {member.mention}",
                    color=0x34D399,
                    target_user=member,
                )
                await q_msg.edit(embed=solved_embed)
            except Exception:
                pass

            user_levels[(message.guild.id, member.id)] += 1
            add_coins(message.guild, member.id, 150, persist=True)
            new_lvl = user_levels[(message.guild.id, member.id)]
            win_embed = neon_embed(
                "🏆 CORRECT ANSWER!",
                f"{member.mention} nailed the **{q_state['category']}** question!\n"
                f"**Judge Note:** {judge_reason}\n"
                f"**Rewards:** `Level {new_lvl}` & **`+150 Coins`** ⚡",
                color=0x34D399,
                target_user=member,
            )
            await message.reply(embed=win_embed)
            await send_levelup_notification(message.guild, member, new_lvl, fallback_channel=message.channel)
        else:
            try:
                await message.add_reaction("❌")
            except Exception:
                pass

    # 4) Moderation Rules
    if not is_owner_or_staff(member, message.guild):
        if message.mention_everyone or "@everyone" in content.lower():
            await timeout_member(
                message,
                member,
                EVERYONE_TIMEOUT_SECONDS,
                "Unauthorized @everyone mention",
                "📢 @EVERYONE TIMEOUT",
            )
            return

        if not await is_replying_to_owner_or_staff(message):
            spam_tracker[member.id] = [t for t in spam_tracker[member.id] if now - t < SPAM_WINDOW]
            spam_tracker[member.id].append(now)
            if len(spam_tracker[member.id]) >= SPAM_LIMIT:
                spam_tracker[member.id].clear()
                await timeout_member(
                    message,
                    member,
                    SPAM_TIMEOUT_SECONDS,
                    "Message spamming",
                    "⏳ SPAM TIMEOUT",
                )
                return

    await bot.process_commands(message)


# ==========================================================
#   9. COMMANDS (SHOP, ADD_ROLE, WALLET, AI, GAMES, MOD)
# ==========================================================
def is_server_owner():
    async def predicate(ctx):
        if ctx.guild and ctx.author.id == ctx.guild.owner_id:
            return True
        await ctx.send(
            embed=neon_embed("❌ Access Denied", "Only the **Server Owner** can use this command.", 0xEF4444, ctx.author)
        )
        return False

    return commands.check(predicate)


@bot.command(name="add_role")
@is_server_owner()
async def add_role(ctx, *, raw_args: str = None):
    """Usage: !add_role <Role name> <hex color> [optional price]"""
    if not raw_args:
        await ctx.send("❌ Usage: **`!add_role <Role name> <#hexcolor>`**\nExample: `!add_role Cyber King #00f5ff`")
        return

    tokens = raw_args.strip().split()
    price = DEFAULT_ADDED_ROLE_PRICE
    color_hex = "#00f5ff"

    # Parse optional trailing price
    if len(tokens) >= 2 and tokens[-1].isdigit():
        price = max(1, int(tokens.pop()))

    # Parse trailing hex color code
    if tokens and re.fullmatch(r"#?[0-9a-fA-F]{6}", tokens[-1]):
        color_hex = tokens.pop()
    else:
        await ctx.send("❌ Please include a valid 6-digit hex color code at the end!\nExample: `!add_role Cyber King #00f5ff`")
        return

    role_name = " ".join(tokens).strip()
    if not role_name:
        await ctx.send("❌ Please provide a role name!\nExample: `!add_role Cyber King #00f5ff`")
        return

    color_int = int(color_hex.lstrip("#"), 16)
    clean_hex = f"#{color_hex.lstrip('#').upper()}"

    try:
        existing_role = discord.utils.get(ctx.guild.roles, name=role_name)
        if not existing_role:
            existing_role = await ctx.guild.create_role(
                name=role_name,
                color=discord.Color(color_int),
                reason=f"Added to Neon Shop by {ctx.author} | Safi Guard",
            )
        else:
            await existing_role.edit(color=discord.Color(color_int), reason="Updated color via !add_role")

        role_id = f"custom_{int(time.time())}"
        custom_shop_roles[ctx.guild.id].append({
            "id": role_id,
            "name": role_name,
            "price": price,
            "color": color_int,
            "emoji": "💎",
        })
        save_persistent_data()

        embed = neon_embed(
            "✨ New Role Added to Shop!",
            f"**Role:** {existing_role.mention}\n"
            f"**Color:** `{clean_hex}`\n"
            f"**Shop Price:** **`{format_coins(price)}` Coins**\n\n"
            f"Run **`!shop_active`** to display the updated Neon Role Shop!",
            color=color_int,
            target_user=ctx.author,
        )
        await ctx.send(embed=embed)
    except discord.Forbidden:
        await ctx.send("❌ Missing `Manage Roles` permission or bot role hierarchy is too low.")


@bot.command(name="shop_active")
@is_server_owner()
async def shop_active(ctx):
    items = get_shop_items(ctx.guild.id)
    lines = []
    for item in items:
        desc = " *(Custom Name & Hex Color)*" if item["id"] == "custom" else ""
        lines.append(f"{item['emoji']} **{item['name']}** — **`{format_coins(item['price'])}`** Coins{desc}")

    embed = neon_embed(
        "🛍️ NEON VECTARIA ROLE SHOP",
        "┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓\n"
        "🪙 **`+20 Coins`** per chat message\n"
        "🎁 **`+50 Coins`** daily every 24 hours\n"
        "🏆 **`+150 Coins`** per Trivia Win\n"
        "┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛\n\n"
        + "\n".join(lines),
        color=0xD946EF,
    )
    embed.add_field(
        name="💳 Quick Commands",
        value="`!wallet` • `!profile` • `!leaderboard` • `!add_role <name> <#hex>`",
        inline=False,
    )
    await ctx.send(embed=embed, view=RoleShopView(ctx.guild.id))


@bot.command(aliases=["bal", "coins"])
async def wallet(ctx, member: discord.Member = None):
    target = member or ctx.author
    bal = get_balance(ctx.guild, target.id)
    embed = neon_embed(
        "🪙 Neon Wallet Balance",
        f"**Member:** {target.mention}\n**Balance:** **`{format_coins(bal)}` Coins**\n*Daily 24H Bonus: `+{DAILY_BONUS_COINS}` Coins*",
        color=0xFBBF24,
        target_user=target,
    )
    await ctx.send(embed=embed)


@bot.command(name="leaderboard", aliases=["lb", "top"])
async def leaderboard(ctx):
    entries = [
        (uid, bal)
        for (gid, uid), bal in wallet_balances.items()
        if gid == ctx.guild.id and uid != ctx.guild.owner_id
    ]
    entries.sort(key=lambda x: x[1], reverse=True)
    if not entries:
        await ctx.send(embed=neon_embed("🏆 Coin Leaderboard", "No member coin records yet. Start chatting to earn `+20 Coins/msg`!", 0xFBBF24, ctx.author))
        return
    medals = ["🥇", "🥈", "🥉"]
    lines = []
    for idx, (uid, bal) in enumerate(entries[:10], 1):
        badge = medals[idx - 1] if idx <= 3 else f"**{idx}.**"
        m = ctx.guild.get_member(uid)
        name = m.mention if m else f"`User {uid}`"
        lvl = user_levels[(ctx.guild.id, uid)]
        lines.append(f"{badge} {name} — **`{format_coins(bal)}`** Coins *(Lvl {lvl})*")
    await ctx.send(embed=neon_embed("🏆 Top Active Players", "\n".join(lines), 0xFBBF24, ctx.author))


@bot.command(aliases=["give", "pay"])
@is_server_owner()
async def send(ctx, member: discord.Member, amount: int):
    if amount <= 0:
        await ctx.send("❌ Enter a valid positive coin amount.")
        return
    owner_bal = get_balance(ctx.guild, ctx.author.id)
    if owner_bal < amount:
        await ctx.send(f"❌ Insufficient balance. You have `{format_coins(owner_bal)}` coins.")
        return

    add_coins(ctx.guild, ctx.author.id, -amount, persist=False)
    add_coins(ctx.guild, member.id, amount, persist=True)

    embed = neon_embed(
        "💸 Coins Transferred!",
        f"{ctx.author.mention} sent **`{format_coins(amount)}` coins** to {member.mention}!\n"
        f"**{member.display_name}'s Balance:** `{format_coins(get_balance(ctx.guild, member.id))}` coins\n"
        f"**Owner Balance:** `{format_coins(get_balance(ctx.guild, ctx.author.id))}` coins",
        color=0x34D399,
        target_user=member,
    )
    await ctx.send(embed=embed)


@bot.command()
async def profile(ctx, member: discord.Member = None):
    target = member or ctx.author
    lvl = user_levels[(ctx.guild.id, target.id)]
    bal = get_balance(ctx.guild, target.id)
    embed = neon_embed("🪪 Neon Player Profile", color=0xD946EF, target_user=target)
    embed.add_field(name="👤 Member", value=target.mention, inline=True)
    embed.add_field(name="🪙 Coins", value=f"**`{format_coins(bal)}`**", inline=True)
    embed.add_field(name="🌟 Level", value=f"**`Level {lvl}`**", inline=True)
    embed.add_field(name="🆔 User ID", value=f"`{target.id}`", inline=True)
    embed.add_field(name="🎁 Daily Bonus", value=f"`+{DAILY_BONUS_COINS} / 24h`", inline=True)
    await ctx.send(embed=embed)


@bot.command(name="api")
@is_server_owner()
async def set_api(ctx, *, raw_key: str = None):
    cleaned_key = (raw_key or "").strip().strip("()")
    try:
        await ctx.message.delete()
    except Exception:
        pass
    if not cleaned_key:
        await ctx.send("❌ Usage: `!api YOUR_GEMINI_API_KEY`", delete_after=8)
        return
    guild_gemini_keys[ctx.guild.id] = cleaned_key
    save_persistent_data()
    await ctx.send(
        embed=neon_embed("🔑 Gemini API Connected", f"AI Trivia, AI Judge, and `!ai` are now live (`{GEMINI_MODEL}`).", 0x34D399, ctx.author),
        delete_after=10,
    )
    await send_security_log(ctx.guild, "🔑 Gemini API Configured", f"**Owner:** {ctx.author.mention}\n**Model:** `{GEMINI_MODEL}`", 0x34D399, ctx.author)


@bot.command(name="ai")
async def ai_ask(ctx, *, question: str = None):
    if not question:
        await ctx.send("❌ Usage: `!ai <your question>`")
        return
    if not get_guild_api_key(ctx.guild.id if ctx.guild else None):
        await ctx.send("⚠️ Server owner must run `!api <KEY>` first.")
        return
    async with ctx.typing():
        answer, err = await call_gemini_async(
            question,
            system_instruction="You are Safi Guard AI. Answer clearly and concisely.",
            guild_id=ctx.guild.id,
            return_error=True,
        )
    if not answer:
        await ctx.send(f"⚠️ AI Error: `{err}`")
        return
    embed = neon_embed("⚡ Safi Guard • Gemini AI", color=0x00F5FF, target_user=ctx.author)
    embed.add_field(name="❓ Question", value=question[:500], inline=False)
    embed.add_field(name="💡 Answer", value=answer[:1900], inline=False)
    await ctx.send(embed=embed)


@bot.command()
@is_server_owner()
async def security(ctx):
    security_log_channels[ctx.guild.id] = ctx.channel.id
    save_persistent_data()
    await ctx.send(embed=neon_embed("🛡️ Security Logs Channel Set", f"All audit logs will be sent exclusively to {ctx.channel.mention}.", 0x00F5FF, ctx.author))


@bot.command()
@is_server_owner()
async def lvlup(ctx):
    lvlup_channels[ctx.guild.id] = ctx.channel.id
    save_persistent_data()
    await ctx.send(embed=neon_embed("🌟 Level-Up Channel Set", f"Trivia level-up alerts will post in {ctx.channel.mention}.", 0x34D399, ctx.author))


@bot.command()
@is_server_owner()
async def question_bot(ctx):
    question_channels.add(ctx.channel.id)
    save_persistent_data()
    await ctx.send(
        embed=neon_embed("🎮 AI Gaming Trivia Activated", f"Unique Minecraft, Vectaria.io & Streamer questions drop in {ctx.channel.mention} every 2 hours!", 0xD946EF, ctx.author)
    )
    await post_hard_question(ctx.channel)


WIN_COMBOS = [(0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6), (1, 4, 7), (2, 5, 8), (0, 4, 8), (2, 4, 6)]


def check_ttt_winner(board):
    for a, b, c in WIN_COMBOS:
        if board[a] != " " and board[a] == board[b] == board[c]:
            return board[a]
    return "DRAW" if " " not in board else None


class TTTButton(discord.ui.Button):
    def __init__(self, idx: int):
        super().__init__(style=discord.ButtonStyle.secondary, label="\u200b", row=idx // 3)
        self.idx = idx

    async def callback(self, interaction: discord.Interaction):
        view: TicTacToeView = self.view
        curr = view.player_x if view.turn == "X" else view.player_o
        if curr is None and interaction.user.id != view.player_x.id:
            await interaction.response.send_message("❌ Not your match.", ephemeral=True)
            return
        if curr and interaction.user.id != curr.id:
            await interaction.response.send_message("❌ Wait for your turn!", ephemeral=True)
            return
        if view.board[self.idx] != " ":
            await interaction.response.send_message("❌ Cell already taken.", ephemeral=True)
            return
        view.board[self.idx] = view.turn
        self.label = "❌" if view.turn == "X" else "⭕"
        self.style = discord.ButtonStyle.danger if view.turn == "X" else discord.ButtonStyle.primary
        self.disabled = True
        res = check_ttt_winner(view.board)
        if res:
            for item in view.children:
                item.disabled = True
            view.stop()
            txt = (
                "🤝 **Draw!**"
                if res == "DRAW"
                else (f"🏆 {view.player_x.mention} wins!" if res == "X" else f"🏆 {view.player_o.mention if view.player_o else 'Safi Guard AI'} wins!")
            )
            await interaction.response.edit_message(content=txt, view=view)
            return
        view.turn = "O" if view.turn == "X" else "X"
        if view.player_o is None and view.turn == "O":
            empty = [i for i, c in enumerate(view.board) if c == " "]
            if empty:
                pick = random.choice(empty)
                view.board[pick] = "O"
                b = view.children[pick]
                b.label = "⭕"
                b.style = discord.ButtonStyle.primary
                b.disabled = True
                br = check_ttt_winner(view.board)
                if br:
                    for item in view.children:
                        item.disabled = True
                    view.stop()
                    await interaction.response.edit_message(
                        content="🤝 **Draw!**" if br == "DRAW" else "🤖 **Safi Guard AI wins!**",
                        view=view,
                    )
                    return
            view.turn = "X"
        nxt = view.player_x.mention if view.turn == "X" else (view.player_o.mention if view.player_o else "AI")
        await interaction.response.edit_message(content=f"🎮 **Neon Tic-Tac-Toe** • Turn: {nxt}", view=view)


class TicTacToeView(discord.ui.View):
    def __init__(self, px, po):
        super().__init__(timeout=180)
        self.player_x = px
        self.player_o = po
        self.turn = "X"
        self.board = [" "] * 9
        for i in range(9):
            self.add_item(TTTButton(i))


@bot.command(aliases=["tictactoe", "xo"])
async def ttt(ctx, opponent: discord.Member = None):
    if opponent and (opponent.bot or opponent.id == ctx.author.id):
        await ctx.send("❌ Challenge a valid member or run `!ttt` for solo mode.")
        return
    await ctx.send(f"🎮 **Neon Tic-Tac-Toe!** Turn: {ctx.author.mention} (`❌`)", view=TicTacToeView(ctx.author, opponent))


@bot.command(name="help", aliases=["commands", "cmds"])
async def help_cmd(ctx):
    embed = neon_embed("📘 Safi Guard • Command Manual", "Prefix: **`!`**", 0x00F5FF, ctx.author)
    embed.add_field(name="👑 Owner Commands", value="\n".join(f"`{u}` — {d}" for u, d, r in COMMAND_USAGE.values() if r == "Owner"), inline=False)
    embed.add_field(name="🛠️ Staff Commands", value="\n".join(f"`{u}` — {d}" for u, d, r in COMMAND_USAGE.values() if r == "Staff"), inline=False)
    embed.add_field(name="🎮 Public & Economy Commands", value="\n".join(f"`{u}` — {d}" for u, d, r in COMMAND_USAGE.values() if r == "Public"), inline=False)
    await ctx.send(embed=embed)


@bot.command(aliases=["info", "status"])
async def about(ctx):
    up = int(time.time() - START_TIME)
    h, r = divmod(up, 3600)
    m, s = divmod(r, 60)
    embed = neon_embed("⚡ Safi Guard • Neon AI Economy & Security", "Online & protecting the server", 0x00F5FF, ctx.author)
    embed.add_field(name="⏱️ Uptime", value=f"`{h}h {m}m {s}s`", inline=True)
    embed.add_field(name="🏓 Ping", value=f"`{round(bot.latency * 1000)}ms`", inline=True)
    embed.add_field(name="🧠 AI", value=f"`{GEMINI_MODEL}`", inline=True)
    await ctx.send(embed=embed)


@bot.command()
@commands.has_permissions(manage_messages=True)
async def clear(ctx, *args):
    amount = next((int(t) for t in args if t.isdigit()), None)
    if not amount or not (1 <= amount <= 100):
        await ctx.send("❌ Enter a number between `1` and `100` (e.g., `!clear 15`).", delete_after=6)
        return
    try:
        await ctx.message.delete()
    except Exception:
        pass
    deleted = await ctx.channel.purge(limit=amount)
    await ctx.send(embed=neon_embed("🧹 Messages Purged", f"Deleted **`{len(deleted)}`** messages.", 0x00F5FF, ctx.author), delete_after=5)
    await send_security_log(ctx.guild, "🧹 Messages Purged", f"**Channel:** {ctx.channel.mention}\n**Staff:** {ctx.author.mention}\n**Count:** `{len(deleted)}`", 0x00F5FF, ctx.author)


@bot.command()
@commands.has_permissions(ban_members=True)
async def ban(ctx, member: discord.Member, *, reason="Violated rules"):
    ok, diag = can_bot_moderate_member(ctx.guild, member)
    if not ok:
        await ctx.send(embed=neon_embed("❌ Cannot Ban", diag, 0xEF4444, member))
        return
    await member.ban(reason=f"{reason} | By {ctx.author}")
    await ctx.send(embed=neon_embed("🔨 Member Banned", f"{member.mention} banned.\n**Reason:** `{reason}`", 0xEF4444, member))
    await send_security_log(ctx.guild, "🔨 Member Banned", f"**User:** {member.mention} (`{member.id}`)\n**By:** {ctx.author.mention}\n**Reason:** `{reason}`", 0xEF4444, member)


@bot.command()
@commands.has_permissions(ban_members=True)
async def unban(ctx, target: str, *, reason="Unbanned by staff"):
    bans = [entry async for entry in ctx.guild.bans()]
    clean = target.strip().lstrip("<@!").rstrip(">").lower()
    matched = next((e for e in bans if str(e.user.id) == clean or e.user.name.lower() == clean or str(e.user).lower() == clean), None)
    if not matched:
        await ctx.send(embed=neon_embed("🔍 Not Found", f"No banned user matching `{target}`. Run `!bans` first.", 0xF59E0B, ctx.author))
        return
    await ctx.guild.unban(matched.user, reason=reason)
    await ctx.send(embed=neon_embed("🔓 Member Unbanned", f"**{matched.user}** unbanned.\n**Reason:** `{reason}`", 0x34D399, matched.user))
    await send_security_log(ctx.guild, "🔓 Member Unbanned", f"**User:** {matched.user} (`{matched.user.id}`)\n**By:** {ctx.author.mention}", 0x34D399, matched.user)


@bot.command(name="bans", aliases=["banlist", "banned"])
@commands.has_permissions(ban_members=True)
async def ban_list(ctx):
    bans = [entry async for entry in ctx.guild.bans()]
    if not bans:
        await ctx.send(embed=neon_embed("🛡️ Banned List", "No banned users.", 0x34D399, ctx.author))
        return
    lines = [f"**{i}.** `{e.user}` (`{e.user.id}`) — *{e.reason or 'No reason'}*" for i, e in enumerate(bans[:15], 1)]
    await ctx.send(embed=neon_embed(f"🔨 Banned Users ({len(bans)})", "\n".join(lines), 0xEF4444, ctx.author))


@bot.command()
@commands.has_permissions(kick_members=True)
async def kick(ctx, member: discord.Member, *, reason="Violated rules"):
    ok, diag = can_bot_moderate_member(ctx.guild, member)
    if not ok:
        await ctx.send(embed=neon_embed("❌ Cannot Kick", diag, 0xEF4444, member))
        return
    await member.kick(reason=f"{reason} | By {ctx.author}")
    await ctx.send(embed=neon_embed("👢 Member Kicked", f"{member.mention} kicked.", 0xF59E0B, member))
    await send_security_log(ctx.guild, "👢 Member Kicked", f"**User:** {member.mention}\n**By:** {ctx.author.mention}", 0xF59E0B, member)


@bot.command()
@commands.has_permissions(moderate_members=True)
async def timeout(ctx, member: discord.Member, minutes: int = 60, *, reason="Timed out"):
    ok, diag = can_bot_moderate_member(ctx.guild, member)
    if not ok:
        await ctx.send(embed=neon_embed("❌ Cannot Timeout", diag, 0xEF4444, member))
        return
    until = discord.utils.utcnow() + datetime.timedelta(minutes=minutes)
    await member.timeout(until, reason=reason)
    await ctx.send(embed=neon_embed("⏳ Member Timed Out", f"{member.mention} timed out for **`{minutes}`m**.", 0xD946EF, member))
    await send_security_log(ctx.guild, "⏳ Member Timed Out", f"**User:** {member.mention}\n**Duration:** `{minutes}m`", 0xD946EF, member)


@bot.command()
@commands.has_permissions(manage_channels=True)
async def lockdown(ctx):
    ow = ctx.channel.overwrites_for(ctx.guild.default_role)
    ow.send_messages = False
    await ctx.channel.set_permissions(ctx.guild.default_role, overwrite=ow)
    await ctx.send(embed=neon_embed("🔒 Channel Locked", f"{ctx.channel.mention} is locked.", 0xF59E0B, ctx.author))
    await send_security_log(ctx.guild, "🔒 Lockdown", f"**Channel:** {ctx.channel.mention}\n**By:** {ctx.author.mention}", 0xF59E0B, ctx.author)


@bot.command()
@commands.has_permissions(manage_channels=True)
async def unlock(ctx):
    ow = ctx.channel.overwrites_for(ctx.guild.default_role)
    ow.send_messages = None
    await ctx.channel.set_permissions(ctx.guild.default_role, overwrite=ow)
    await ctx.send(embed=neon_embed("🔓 Channel Unlocked", f"{ctx.channel.mention} unlocked.", 0x10B981, ctx.author))
    await send_security_log(ctx.guild, "🔓 Unlock", f"**Channel:** {ctx.channel.mention}\n**By:** {ctx.author.mention}", 0x10B981, ctx.author)


@bot.event
async def on_command_error(ctx, error):
    if isinstance(error, commands.CommandNotFound):
        inv = (ctx.invoked_with or "").lower().strip()
        all_names = list(COMMAND_USAGE.keys())
        matches = list(dict.fromkeys([n for n in all_names if n.startswith(inv)] + difflib.get_close_matches(inv, all_names, n=5, cutoff=0.35)))
        if matches:
            desc = "\n".join(f"• `{COMMAND_USAGE[m][0]}` — {COMMAND_USAGE[m][1]}" for m in matches[:5])
            await ctx.send(embed=neon_embed(f"🔎 Suggestions for `!{inv}`", desc, 0x00F5FF, ctx.author), delete_after=12)
    elif isinstance(error, commands.MissingPermissions):
        await ctx.send(embed=neon_embed("❌ Permission Denied", "Staff only command.", 0xEF4444, ctx.author))


if __name__ == "__main__":
    load_persistent_data()
    keep_alive()
    time.sleep(2)
    token = os.getenv("DISCORD_TOKEN", "").strip()
    if token:
        bot.run(token)
    else:
        print("❌ ERROR: DISCORD_TOKEN missing!")
