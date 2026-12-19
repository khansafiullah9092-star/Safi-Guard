import asyncio
import datetime
import difflib
import json
import math
import os
import random
import re
import time
from collections import defaultdict
from threading import Thread

import discord
from discord.ext import commands, tasks
from flask import Flask, jsonify
import requests

# ==========================================================
#   1. ANIMATED NEON 24/7 KEEP-ALIVE WEB DASHBOARD (LIVE STATS)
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
        body { min-height: 100vh; background: #02040a; color: #f8fafc; display: flex; align-items: center; justify-content: center; overflow: hidden; position: relative; }
        .neon-grid { position: fixed; inset: -100%; width: 300%; height: 300%;
            background-image: linear-gradient(rgba(0,245,255,0.08) 1px, transparent 1px), linear-gradient(90deg, rgba(217,70,239,0.08) 1px, transparent 1px);
            background-size: 46px 46px; animation: gridScroll 20s linear infinite; z-index: 0; }
        @keyframes gridScroll { 0% { transform: translate(0,0); } 100% { transform: translate(-46px,-46px); } }
        .neon-orb { position: fixed; border-radius: 50%; filter: blur(130px); opacity: 0.45; z-index: 0; animation: orbDrift 8s ease-in-out infinite alternate; }
        .orb-cyan { width: 380px; height: 380px; background: #00f5ff; top: 4%; left: 6%; }
        .orb-pink { width: 400px; height: 400px; background: #d946ef; bottom: 5%; right: 6%; animation-delay: 2s; }
        .orb-gold { width: 280px; height: 280px; background: #f59e0b; top: 52%; left: 45%; animation-delay: 4s; }
        @keyframes orbDrift { 0% { transform: translate(0,0) scale(1); } 100% { transform: translate(28px,-30px) scale(1.16); } }
        .neon-card { position: relative; z-index: 2; width: 93%; max-width: 700px; max-height: 96vh; overflow-y: auto; padding: 2.4rem 2rem; border-radius: 32px;
            background: rgba(6,10,22,0.82); backdrop-filter: blur(26px); -webkit-backdrop-filter: blur(26px);
            border: 1.5px solid rgba(0,245,255,0.6);
            box-shadow: 0 0 32px rgba(0,245,255,0.28), 0 0 72px rgba(217,70,239,0.22), 0 25px 80px rgba(0,0,0,0.88);
            text-align: center; animation: cardNeonPulse 3.4s ease-in-out infinite alternate; }
        @keyframes cardNeonPulse { 0% { border-color: rgba(0,245,255,0.55); } 100% { border-color: rgba(217,70,239,0.85); } }
        .laser-sweep { position: absolute; left: -25%; width: 150%; height: 74px; background: linear-gradient(180deg, transparent, rgba(0,245,255,0.24), rgba(217,70,239,0.18), transparent); animation: laserMove 4.2s linear infinite; pointer-events: none; }
        @keyframes laserMove { 0% { top: -25%; } 100% { top: 120%; } }
        .neon-emblem { width: 92px; height: 92px; margin: 0 auto 1.1rem; border-radius: 28px; display: flex; align-items: center; justify-content: center;
            background: rgba(0,245,255,0.1); border: 1.5px solid #00f5ff; box-shadow: 0 0 24px rgba(0,245,255,0.7), inset 0 0 22px rgba(217,70,239,0.45); animation: emblemHover 2.6s ease-in-out infinite; }
        .neon-emblem span { font-size: 2.7rem; filter: drop-shadow(0 0 14px rgba(0,245,255,0.95)); }
        @keyframes emblemHover { 0%,100% { transform: translateY(0) scale(1); } 50% { transform: translateY(-8px) scale(1.07); } }
        .neon-title { font-size: 2.3rem; font-weight: 900; letter-spacing: 2.4px; background: linear-gradient(90deg,#00f5ff,#e879f9,#fbbf24,#34d399,#00f5ff); background-size: 300% auto; -webkit-background-clip: text; -webkit-text-fill-color: transparent; animation: neonFlow 5s linear infinite; }
        @keyframes neonFlow { 0% { background-position: 0% center; } 100% { background-position: 300% center; } }
        .subtext { margin-top: 0.45rem; font-size: 0.92rem; color: #94a3b8; }
        .online-tag { display: inline-flex; align-items: center; gap: 9px; margin-top: 1rem; padding: 7px 22px; border-radius: 999px; background: rgba(16,185,129,0.16); border: 1.5px solid #34d399; box-shadow: 0 0 24px rgba(52,211,153,0.45); color: #6ee7b7; font-size: 0.8rem; font-weight: 800; letter-spacing: 1px; }
        .neon-dot { width: 9px; height: 9px; border-radius: 50%; background: #34d399; box-shadow: 0 0 12px #34d399, 0 0 26px #34d399; animation: dotGlow 1.15s infinite; }
        @keyframes dotGlow { 0%,100% { transform: scale(1); opacity: 1; } 50% { transform: scale(1.5); opacity: 0.4; } }
        .stats-row { display: grid; grid-template-columns: repeat(4,1fr); gap: 12px; margin-top: 1.6rem; }
        .stat-box { background: rgba(3,7,18,0.85); border: 1px solid rgba(0,245,255,0.3); border-radius: 18px; padding: 14px 6px; transition: transform .24s, border-color .24s, box-shadow .24s; }
        .stat-box:hover { transform: translateY(-5px); border-color: #00f5ff; box-shadow: 0 0 22px rgba(0,245,255,0.4); }
        .stat-k { font-size: 0.64rem; text-transform: uppercase; letter-spacing: 0.8px; color: #94a3b8; }
        .stat-v { margin-top: 6px; font-size: 0.98rem; font-weight: 800; }
        .chips { display: flex; flex-wrap: wrap; justify-content: center; gap: 8px; margin-top: 1.4rem; }
        .chip { padding: 6px 13px; border-radius: 999px; font-size: 0.74rem; font-weight: 700; background: rgba(217,70,239,0.12); border: 1px solid rgba(217,70,239,0.5); color: #f5d0fe; }
        .footer-bar { margin-top: 1.6rem; padding-top: 1.1rem; border-top: 1px solid rgba(148,163,184,0.18); font-size: 0.88rem; color: #cbd5e1; }
        .neon-creator { color: #00f5ff; font-weight: 800; text-shadow: 0 0 12px rgba(0,245,255,0.9), 0 0 24px rgba(217,70,239,0.6); }
        @media (max-width: 520px) { .stats-row { grid-template-columns: repeat(2,1fr); } }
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
        <p class="subtext">AI Trivia • Economy • Role Shop • Casino • Smart Moderation</p>
        <div class="online-tag"><span class="neon-dot"></span> <span id="state">NEON CORE ONLINE</span></div>

        <div class="stats-row">
            <div class="stat-box"><div class="stat-k">Servers</div><div class="stat-v" id="servers" style="color:#00f5ff;">–</div></div>
            <div class="stat-box"><div class="stat-k">Members</div><div class="stat-v" id="members" style="color:#e879f9;">–</div></div>
            <div class="stat-box"><div class="stat-k">Ping</div><div class="stat-v" id="ping" style="color:#fbbf24;">–</div></div>
            <div class="stat-box"><div class="stat-k">Uptime</div><div class="stat-v" id="uptime" style="color:#34d399;">00:00:00</div></div>
        </div>

        <div class="chips">
            <span class="chip">🪙 Daily Rewards</span>
            <span class="chip">⭐ XP &amp; Levels</span>
            <span class="chip">🎰 Slots &amp; Coinflip</span>
            <span class="chip">🧠 AI Trivia</span>
            <span class="chip">🛍️ Neon Role Shop</span>
            <span class="chip">⚠️ Warn System</span>
            <span class="chip">🚫 Anti-Link</span>
            <span class="chip">👋 Welcome Cards</span>
            <span class="chip">🛡️ Anti-Nuke</span>
        </div>

        <div class="footer-bar">
            Engineered with precision by <span class="neon-creator">Safi Guard</span> ⚡
        </div>
    </div>

    <script>
        function fmt(sec) {
            const h = String(Math.floor(sec / 3600)).padStart(2, '0');
            const m = String(Math.floor((sec % 3600) / 60)).padStart(2, '0');
            const s = String(sec % 60).padStart(2, '0');
            return h + ':' + m + ':' + s;
        }
        let uptimeBase = 0, fetchedAt = Date.now();
        async function pull() {
            try {
                const r = await fetch('/api/stats');
                const d = await r.json();
                document.getElementById('servers').textContent = d.servers;
                document.getElementById('members').textContent = d.members.toLocaleString();
                document.getElementById('ping').textContent = d.ping === null ? '–' : d.ping + ' ms';
                document.getElementById('state').textContent = d.ready ? 'NEON CORE ONLINE' : 'BOOTING...';
                uptimeBase = d.uptime; fetchedAt = Date.now();
            } catch (e) {}
        }
        function tick() {
            const el = Math.floor((Date.now() - fetchedAt) / 1000);
            document.getElementById('uptime').textContent = fmt(uptimeBase + el);
        }
        pull(); setInterval(pull, 8000); setInterval(tick, 1000);
    </script>
</body>
</html>
"""


@app.route("/")
def home():
    return DASHBOARD_HTML


@app.route("/api/stats")
def api_stats():
    try:
        ready = bot.is_ready()
        lat = bot.latency
        ping = round(lat * 1000) if ready and math.isfinite(lat) else None
        servers = len(bot.guilds) if ready else 0
        members = sum((g.member_count or 0) for g in bot.guilds) if ready else 0
    except Exception:
        ready, ping, servers, members = False, None, 0, 0
    return jsonify(
        {"ready": ready, "servers": servers, "members": members, "ping": ping, "uptime": int(time.time() - START_TIME)}
    )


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
welcome_channels: dict[int, int] = {}
question_channels: set[int] = set()
antilink_guilds: set[int] = set()
asked_questions_history: dict[int, list[str]] = defaultdict(list)
user_xp: dict[tuple[int, int], int] = defaultdict(int)
wallet_balances: dict[tuple[int, int], int] = {}
daily_data: dict[tuple[int, int], dict] = {}
warn_data: dict[tuple[int, int], list[dict]] = defaultdict(list)
active_questions: dict[int, dict] = {}
msg_coin_cooldown: dict[tuple[int, int], float] = {}
xp_cooldown: dict[tuple[int, int], float] = {}
trivia_cooldown: dict[tuple[int, int], float] = {}
nuke_tracker: dict[int, list[float]] = defaultdict(list)
spam_tracker: dict[int, list[float]] = defaultdict(list)


def save_persistent_data():
    payload = {
        "gemini_keys": {str(k): v for k, v in guild_gemini_keys.items()},
        "security_logs": {str(k): v for k, v in security_log_channels.items()},
        "lvlup_channels": {str(k): v for k, v in lvlup_channels.items()},
        "welcome_channels": {str(k): v for k, v in welcome_channels.items()},
        "question_channels": list(question_channels),
        "antilink": list(antilink_guilds),
        "asked_questions": {str(k): v[-30:] for k, v in asked_questions_history.items()},
        "xp": {f"{g}:{u}": x for (g, u), x in user_xp.items()},
        "wallets": {f"{g}:{u}": b for (g, u), b in wallet_balances.items()},
        "daily": {f"{g}:{u}": d for (g, u), d in daily_data.items()},
        "warns": {f"{g}:{u}": w for (g, u), w in warn_data.items() if w},
    }
    try:
        tmp = DATA_FILE + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(payload, f, indent=2)
        os.replace(tmp, DATA_FILE)
    except Exception as exc:
        print(f"⚠️ Failed saving data: {exc}")


def _split_key(pair: str) -> tuple[int, int]:
    g_str, u_str = pair.split(":", 1)
    return int(g_str), int(u_str)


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
        for k, v in data.get("welcome_channels", {}).items():
            welcome_channels[int(k)] = int(v)
        for cid in data.get("question_channels", []):
            question_channels.add(int(cid))
        for gid in data.get("antilink", []):
            antilink_guilds.add(int(gid))
        for k, v in data.get("asked_questions", {}).items():
            asked_questions_history[int(k)] = list(v)
        for pair, lvl in data.get("levels", {}).items():  # migrate old level-only data
            user_xp[_split_key(pair)] = xp_for_level(int(lvl))
        for pair, xp in data.get("xp", {}).items():
            user_xp[_split_key(pair)] = int(xp)
        for pair, bal in data.get("wallets", {}).items():
            wallet_balances[_split_key(pair)] = int(bal)
        for pair, d in data.get("daily", {}).items():
            daily_data[_split_key(pair)] = d
        for pair, w in data.get("warns", {}).items():
            warn_data[_split_key(pair)] = list(w)
    except Exception as exc:
        print(f"⚠️ Failed loading data: {exc}")


# ==========================================================
#   3. GEMINI API CLIENT (NON-BLOCKING THREAD SAFE)
# ==========================================================
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-2.5-flash").strip()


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
    for m in [GEMINI_MODEL, "gemini-2.5-flash", "gemini-2.5-flash-lite"]:
        clean_m = m.strip().removeprefix("models/")
        if clean_m and clean_m != "gemini-2.0-flash" and clean_m not in models_to_try:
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


def _parse_json_reply(raw: str) -> dict:
    cleaned = re.sub(r"^```(?:json)?\s*|\s*```$", "", raw.strip(), flags=re.IGNORECASE)
    return json.loads(cleaned)


async def gemini_generate_gaming_question(guild_id: int, recent_questions: list[str]):
    topic = random.choice(["Minecraft", "Vectaria.io", "Famous Gaming YouTubers & Streamers"])
    avoid_block = "\n".join(f"- {q}" for q in recent_questions[-15:]) if recent_questions else "None yet."

    prompt = (
        f"Create ONE fresh, interesting, challenging trivia question about: {topic}.\n"
        f"Do NOT repeat or paraphrase any of these previously asked questions:\n{avoid_block}\n\n"
        "Return strictly JSON with keys:\n"
        "- 'category': short label (e.g., 'Minecraft', 'Vectaria.io', 'Game Streamers')\n"
        "- 'question': the question text\n"
        "- 'answer': concise factual answer"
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
            parsed = _parse_json_reply(raw)
            q = str(parsed.get("question", "")).strip()
            a = str(parsed.get("answer", "")).strip()
            c = str(parsed.get("category", topic)).strip()
            if q and a:
                return q, a, c
        except Exception:
            pass
    return None, None, None


async def gemini_judge_answer(question: str, expected_answer: str, user_guess: str, guild_id: int) -> tuple[bool, str]:
    prompt = (
        f"Trivia Question: {question}\n"
        f"Reference Correct Answer: {expected_answer}\n"
        f"Player's Guess: {user_guess}\n\n"
        "Strictly judge whether the player's guess is factually CORRECT.\n"
        "Do NOT mark wrong, vague, or unrelated answers as correct. Minor spelling typos are okay only if the intent clearly matches.\n"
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
            parsed = _parse_json_reply(raw)
            return bool(parsed.get("correct", False)), str(parsed.get("reason", "")).strip()[:160]
        except Exception as exc:
            return False, f"Parse error: {exc}"
    return False, "AI judge unavailable or API key missing."


# ==========================================================
#   4. BOT CONFIG, XP/LEVEL MATH, WALLET & ROLE SHOP DATA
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
WARN_LIMIT = 3
WARN_TIMEOUT_MINUTES = 1440  # 24h after reaching the warn limit

COINS_PER_MESSAGE = 20
XP_PER_MESSAGE = (15, 25)
XP_COOLDOWN = 30
TRIVIA_WIN_COINS = 150
TRIVIA_WIN_XP = 300
OWNER_START_COINS = 8_000_000_000  # 8 Billion Coins
CUSTOM_ROLE_PRICE = 18_000

DAILY_BASE = 500
DAILY_STREAK_BONUS = 100
DAILY_STREAK_CAP = 10
MIN_BET = 10
MAX_BET = 100_000

URL_PATTERN = re.compile(r"(https?://|discord\.gg/|discord\.com/invite/|www\.)\S+", re.IGNORECASE)

env_log_id = os.getenv("LOG_CHANNEL_ID", "0").strip()
DEFAULT_LOG_CHANNEL_ID = int(env_log_id) if env_log_id.isdigit() else 0

ROLE_SHOP_ITEMS = [
    {"id": "rookie",   "name": "✦ ᴠᴇᴄᴛᴀʀɪᴀ ʀᴏᴏᴋɪᴇ",  "price": 400,               "color": 0x38bdf8, "emoji": "✦"},
    {"id": "builder",  "name": "◈ ʙʟᴏᴄᴋ ʙᴜɪʟᴅᴇʀ",    "price": 900,               "color": 0x34d399, "emoji": "◈"},
    {"id": "pvp",      "name": "⚔ ᴘᴠᴘ ᴄʜᴀʟʟᴇɴɢᴇʀ",   "price": 1800,              "color": 0xf97316, "emoji": "⚔"},
    {"id": "redstone", "name": "❖ ʀᴇᴅꜱᴛᴏɴᴇ ᴡɪᴢᴀʀᴅ",  "price": 3500,              "color": 0xef4444, "emoji": "❖"},
    {"id": "elite",    "name": "♛ ꜱᴇʀᴠᴇʀ ᴇʟɪᴛᴇ",     "price": 6500,              "color": 0xa855f7, "emoji": "♛"},
    {"id": "legend",   "name": "★ ᴀᴜʀᴀ ʟᴇɢᴇɴᴅ",      "price": 11000,             "color": 0xfbbf24, "emoji": "★"},
    {"id": "custom",   "name": "👑 ᴄᴜꜱᴛᴏᴍ ʀᴏʟᴇ",     "price": CUSTOM_ROLE_PRICE, "color": 0x00f5ff, "emoji": "👑"},
]

# command key: (usage, description, category)
COMMAND_USAGE = {
    "daily": ("!daily", "Claim your daily coins. Keep a streak for bigger rewards!", "economy"),
    "wallet": ("!wallet [@user]", "Check wallet coin balance.", "economy"),
    "profile": ("!profile [@user]", "Full player card: coins, level, XP, rank.", "economy"),
    "rank": ("!rank [@user]", "XP progress bar and server rank.", "economy"),
    "leaderboard": ("!leaderboard [coins|xp]", "Top 10 players by coins or XP.", "economy"),
    "shop": ("!shop", "Open the Neon Vectaria Role Shop.", "economy"),
    "slots": ("!slots <bet>", "Spin the neon slot machine.", "games"),
    "coinflip": ("!coinflip <heads|tails> <bet>", "Double your coins on a 50/50 flip.", "games"),
    "ttt": ("!ttt [@user]", "Neon Tic-Tac-Toe vs AI or a friend.", "games"),
    "ai": ("!ai <question>", "Ask Gemini AI anything.", "games"),
    "about": ("!about", "Bot uptime, latency, servers and AI model.", "info"),
    "userinfo": ("!userinfo [@user]", "Account age, join date, roles.", "info"),
    "serverinfo": ("!serverinfo", "Server stats at a glance.", "info"),
    "avatar": ("!avatar [@user]", "Show a member's avatar in full size.", "info"),
    "help": ("!help", "Interactive command menu.", "info"),
    "clear": ("!clear <amount>", "Bulk-delete 1-100 messages.", "moderation"),
    "ban": ("!ban @user [reason]", "Ban a member.", "moderation"),
    "unban": ("!unban <id_or_name> [reason]", "Unban a user by ID or username.", "moderation"),
    "bans": ("!bans", "View banned users list.", "moderation"),
    "kick": ("!kick @user [reason]", "Kick a member.", "moderation"),
    "timeout": ("!timeout @user [minutes] [reason]", "Timeout a member (default 60 min).", "moderation"),
    "warn": ("!warn @user [reason]", f"Warn a member. {WARN_LIMIT} warns = auto timeout.", "moderation"),
    "warnings": ("!warnings [@user]", "List warnings of a member.", "moderation"),
    "clearwarns": ("!clearwarns @user", "Reset all warnings of a member.", "moderation"),
    "lockdown": ("!lockdown", "Lock current channel for @everyone.", "moderation"),
    "unlock": ("!unlock", "Unlock current channel.", "moderation"),
    "send": ("!send @user <amount>", "Transfer coins from Owner's balance.", "owner"),
    "shop_active": ("!shop_active", "Post the Role Shop panel in this channel.", "owner"),
    "api": ("!api <API_KEY>", "Connect the Gemini API key.", "owner"),
    "security": ("!security", "Set Security Logs channel.", "owner"),
    "lvlup": ("!lvlup", "Set channel for level-up alerts.", "owner"),
    "setwelcome": ("!setwelcome", "Send welcome cards in this channel.", "owner"),
    "welcome_off": ("!welcome_off", "Disable welcome cards.", "owner"),
    "antilink": ("!antilink", "Toggle Anti-Link protection for non-staff.", "owner"),
    "question_bot": ("!question_bot", "Start 2-hour AI Gaming Trivia here.", "owner"),
    "question_stop": ("!question_stop", "Stop trivia in this channel.", "owner"),
}

HELP_CATEGORIES = {
    "economy": ("🪙 Economy & Profile", 0xFBBF24),
    "games": ("🎮 Games & AI", 0xD946EF),
    "info": ("ℹ️ Info", 0x00F5FF),
    "moderation": ("🛠️ Moderation (Staff)", 0xEF4444),
    "owner": ("👑 Owner Setup", 0x34D399),
}

PRESENCES = [
    discord.Activity(type=discord.ActivityType.watching, name="⚡ Safi Guard • !help | !daily"),
    discord.Activity(type=discord.ActivityType.playing, name="🎮 Minecraft • Vectaria.io Trivia"),
    discord.Activity(type=discord.ActivityType.listening, name="🪙 +20 Coins/Msg • Neon Core"),
    discord.Activity(type=discord.ActivityType.playing, name="🎰 !slots • !coinflip"),
]

SLOT_SYMBOLS = ["🍒", "🍋", "🔔", "⭐", "💎", "7️⃣"]
SLOT_WEIGHTS = [30, 25, 18, 12, 9, 6]


# ---------- XP / level helpers ----------
def xp_for_level(level: int) -> int:
    return 100 * (max(level, 1) - 1) ** 2


def level_from_xp(xp: int) -> int:
    return int(math.sqrt(max(xp, 0) / 100)) + 1


def progress_bar(cur: int, total: int, length: int = 14) -> str:
    total = max(total, 1)
    filled = max(0, min(length, int(length * cur / total)))
    return "▰" * filled + "▱" * (length - filled)


def get_level(guild: discord.Guild, user_id: int) -> int:
    return level_from_xp(user_xp[(guild.id, user_id)])


def get_rank_position(guild: discord.Guild, user_id: int, by: str = "xp") -> int:
    source = user_xp if by == "xp" else wallet_balances
    entries = sorted(
        ((uid, val) for (gid, uid), val in source.items() if gid == guild.id and uid != guild.owner_id),
        key=lambda x: x[1],
        reverse=True,
    )
    for idx, (uid, _) in enumerate(entries, 1):
        if uid == user_id:
            return idx
    return len(entries) + 1


# ---------- permissions ----------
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
    if not ref_msg or not getattr(ref_msg, "author", None):
        return False
    target_member = (
        ref_msg.author
        if isinstance(ref_msg.author, discord.Member)
        else message.guild.get_member(ref_msg.author.id)
    )
    if not target_member:
        return False
    return is_owner_or_staff(target_member, message.guild)


# ---------- wallet ----------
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


# ---------- embeds & logs ----------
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
    embed.set_footer(text="⚡ Safi Guard Neon Core • AI Security & Economy")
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
        except (discord.Forbidden, discord.HTTPException):
            pass


async def send_levelup_notification(
    guild: discord.Guild, member: discord.Member, new_level: int, bonus: int, reason: str, fallback_channel=None
):
    target_ch = None
    if guild and guild.id in lvlup_channels:
        target_ch = guild.get_channel(lvlup_channels[guild.id])
    target_ch = target_ch or fallback_channel
    if not target_ch:
        return
    embed = neon_embed(
        "⚡ LEVEL UP UNLOCKED!",
        f"{member.mention} just reached **Level {new_level}**!\n*{reason}*",
        color=0x34D399,
        target_user=member,
    )
    embed.add_field(name="👤 Player", value=member.mention, inline=True)
    embed.add_field(name="🌟 New Level", value=f"**Level {new_level}**", inline=True)
    embed.add_field(name="🪙 Level Bonus", value=f"**+{format_coins(bonus)} Coins**", inline=True)
    try:
        await target_ch.send(embed=embed)
    except (discord.Forbidden, discord.HTTPException):
        pass


async def grant_xp(guild: discord.Guild, member: discord.Member, amount: int, channel, reason: str) -> int:
    key = (guild.id, member.id)
    old_level = level_from_xp(user_xp[key])
    user_xp[key] += amount
    new_level = level_from_xp(user_xp[key])
    if new_level > old_level:
        bonus = 50 * new_level
        add_coins(guild, member.id, bonus, persist=True)
        await send_levelup_notification(guild, member, new_level, bonus, reason, fallback_channel=channel)
    return new_level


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
        f"**{q_text}**\n\n*AI strictly judges every answer! First correct answer wins "
        f"**+{TRIVIA_WIN_XP} XP** & **+{TRIVIA_WIN_COINS} Coins**.*",
        color=0xD946EF,
    )
    embed.add_field(name="⏱️ Schedule", value="Every 2 Hours", inline=True)
    embed.add_field(name="🧠 Judge", value="Gemini AI Live", inline=True)
    embed.add_field(name="🏆 Reward", value=f"`+{TRIVIA_WIN_XP} XP` `+{TRIVIA_WIN_COINS} 🪙`", inline=True)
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
        super().__init__(
            label=f"{item['emoji']} {item['price']:,} Coins",
            style=style,
            custom_id=f"shop_buy_{item['id']}",
            row=ROLE_SHOP_ITEMS.index(item) // 4,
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
                await interaction.response.send_message(f"ℹ️ You already own **{role.name}**!", ephemeral=True)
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
    def __init__(self):
        super().__init__(timeout=None)
        for item in ROLE_SHOP_ITEMS:
            self.add_item(RoleShopButton(item))


def build_shop_embed() -> discord.Embed:
    lines = []
    for item in ROLE_SHOP_ITEMS:
        desc = " *(Create your own role name & hex color!)*" if item["id"] == "custom" else ""
        lines.append(f"{item['emoji']} **{item['name']}** — **`{format_coins(item['price'])}`** Coins{desc}")

    embed = neon_embed(
        "🛍️ NEON VECTARIA ROLE SHOP",
        f"Earn **`+{COINS_PER_MESSAGE} Coins`** per chat message, **`+{TRIVIA_WIN_COINS}`** for AI Trivia wins, "
        f"and claim **`!daily`** rewards!\n"
        "Click any button below to buy a role instantly. Coins go straight to the Server Owner.\n\n"
        + "\n".join(lines),
        color=0xD946EF,
    )
    embed.add_field(
        name="💳 Your Wallet",
        value="Run **`!wallet`** or **`!profile`** to check your balance anytime.",
        inline=False,
    )
    return embed


# ==========================================================
#   6. HELP MENU (DROPDOWN), BACKGROUND LOOPS & READY EVENT
# ==========================================================
def build_help_embed(category: str | None, author) -> discord.Embed:
    if category is None:
        embed = neon_embed(
            "📘 Safi Guard • Command Center",
            "Prefix: **`!`**\nPick a category from the dropdown below to see every command.\n\n"
            + "\n".join(
                f"{title} — `{sum(1 for v in COMMAND_USAGE.values() if v[2] == key)}` commands"
                for key, (title, _) in HELP_CATEGORIES.items()
            ),
            0x00F5FF,
            author,
        )
        embed.add_field(
            name="✨ Quick Start",
            value="`!daily` → free coins  •  `!shop` → buy roles  •  `!slots 100` → try your luck  •  `!rank` → your progress",
            inline=False,
        )
        return embed
    title, color = HELP_CATEGORIES[category]
    lines = [f"`{u}`\n└ {d}" for u, d, c in COMMAND_USAGE.values() if c == category]
    return neon_embed(title, "\n".join(lines), color, author)


class HelpSelect(discord.ui.Select):
    def __init__(self, author):
        self.author = author
        options = [discord.SelectOption(label="Overview", value="home", emoji="🏠", description="Back to the main menu")]
        emojis = {"economy": "🪙", "games": "🎮", "info": "ℹ️", "moderation": "🛠️", "owner": "👑"}
        for key, (title, _) in HELP_CATEGORIES.items():
            options.append(discord.SelectOption(label=title.split(" ", 1)[1], value=key, emoji=emojis[key]))
        super().__init__(placeholder="📂 Choose a command category...", options=options)

    async def callback(self, interaction: discord.Interaction):
        if interaction.user.id != self.author.id:
            await interaction.response.send_message("❌ Run `!help` yourself to use this menu.", ephemeral=True)
            return
        choice = self.values[0]
        await interaction.response.edit_message(embed=build_help_embed(None if choice == "home" else choice, self.author))


class HelpView(discord.ui.View):
    def __init__(self, author):
        super().__init__(timeout=120)
        self.add_item(HelpSelect(author))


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
            except (discord.Forbidden, discord.HTTPException):
                pass


@tasks.loop(seconds=60)
async def periodic_save():
    save_persistent_data()


@tasks.loop(minutes=10)
async def cleanup_caches():
    now = time.time()
    for cache, ttl in ((msg_coin_cooldown, 60), (xp_cooldown, 120), (trivia_cooldown, 60)):
        for k in [k for k, t in cache.items() if now - t > ttl]:
            cache.pop(k, None)
    for tracker in (spam_tracker, nuke_tracker):
        for k in [k for k, v in tracker.items() if not v or now - v[-1] > 300]:
            tracker.pop(k, None)


@scheduled_hard_questions.before_loop
async def before_questions():
    await bot.wait_until_ready()


@periodic_save.before_loop
async def before_save():
    await bot.wait_until_ready()


@bot.event
async def on_ready():
    bot.add_view(RoleShopView())
    print("==============================================")
    print("   🛡️ SAFI GUARD NEON AI IS NOW ONLINE")
    print(f"   🤖 Bot Account : {bot.user}")
    print(f"   🌐 Servers     : {len(bot.guilds)}")
    print("==============================================")
    for loop in (cycle_presence, scheduled_hard_questions, periodic_save, cleanup_caches):
        if not loop.is_running():
            loop.start()


@bot.event
async def on_member_join(member: discord.Member):
    cid = welcome_channels.get(member.guild.id)
    ch = member.guild.get_channel(cid) if cid else None
    if not ch:
        return
    embed = neon_embed(
        "👋 WELCOME TO THE SERVER!",
        f"Hey {member.mention}, welcome to **{member.guild.name}**! 🎉\n\n"
        f"You are member **#{member.guild.member_count:,}**.\n"
        f"💬 Chat to earn **`+{COINS_PER_MESSAGE} coins`** per message\n"
        "🎁 Claim your first **`!daily`** reward\n"
        "🛍️ Check **`!shop`** for neon roles\n"
        "📘 Need help? Type **`!help`**",
        color=0x00F5FF,
        target_user=member,
    )
    try:
        await ch.send(content=member.mention, embed=embed)
    except (discord.Forbidden, discord.HTTPException):
        pass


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
    try:
        async for entry in guild.audit_logs(limit=1, action=discord.AuditLogAction.ban):
            if entry.target and entry.target.id == user.id:
                await process_nuke_action(guild, entry.user, "ban")
                break
    except discord.Forbidden:
        pass


@bot.event
async def on_member_remove(member):
    try:
        async for entry in member.guild.audit_logs(limit=1, action=discord.AuditLogAction.kick):
            if (
                entry.target
                and entry.target.id == member.id
                and (datetime.datetime.now(datetime.timezone.utc) - entry.created_at).total_seconds() < 6
            ):
                await process_nuke_action(member.guild, entry.user, "kick")
                break
    except discord.Forbidden:
        pass


async def timeout_member(message: discord.Message, member: discord.Member, duration_seconds: int, reason: str, title: str):
    try:
        await message.delete()
    except (discord.Forbidden, discord.NotFound):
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
#   8. MESSAGE LISTENER (COINS, XP, TRIVIA, ANTI-LINK, SPAM)
# ==========================================================
@bot.event
async def on_message(message):
    if message.author.bot or not message.guild:
        return

    member = message.author
    content = (message.content or "").strip()

    if not content:
        return

    is_command = content.startswith("!")
    is_staff = is_owner_or_staff(member, message.guild)

    # 0) Anti-Link (non-staff only)
    if not is_staff and message.guild.id in antilink_guilds and URL_PATTERN.search(content):
        try:
            await message.delete()
        except (discord.Forbidden, discord.NotFound):
            pass
        try:
            await message.channel.send(
                embed=neon_embed("🚫 Links Not Allowed", f"{member.mention}, links are blocked in this server.", 0xF59E0B, member),
                delete_after=6,
            )
        except discord.HTTPException:
            pass
        await send_security_log(
            message.guild,
            "🚫 Anti-Link Triggered",
            f"**User:** {member.mention} (`{member.id}`)\n**Channel:** {message.channel.mention}",
            0xF59E0B,
            member,
        )
        return

    # 1) Coins + XP per active message
    if not is_command:
        now = time.time()
        ckey = (message.guild.id, member.id)
        if now - msg_coin_cooldown.get(ckey, 0) >= 2.0:
            add_coins(message.guild, member.id, COINS_PER_MESSAGE, persist=False)
            msg_coin_cooldown[ckey] = now
        if now - xp_cooldown.get(ckey, 0) >= XP_COOLDOWN:
            xp_cooldown[ckey] = now
            await grant_xp(message.guild, member, random.randint(*XP_PER_MESSAGE), message.channel, "Active chatting pays off!")

    # 2) Strict AI Gaming Trivia Judging
    q_state = active_questions.get(message.channel.id)
    if q_state and not q_state["solved"] and not is_command:
        tkey = (message.guild.id, member.id)
        if time.time() - trivia_cooldown.get(tkey, 0) >= 4.0:
            trivia_cooldown[tkey] = time.time()
            if not get_guild_api_key(message.guild.id):
                await message.reply("⚠️ Connect Gemini API with **`!api <KEY>`** so AI can judge answers.")
            else:
                is_correct, judge_reason = await gemini_judge_answer(
                    q_state["question"], q_state["answer"], content, message.guild.id
                )
                if is_correct and not q_state["solved"]:
                    q_state["solved"] = True
                    try:
                        q_msg = await message.channel.fetch_message(q_state["message_id"])
                        await q_msg.delete()
                    except Exception:
                        pass

                    add_coins(message.guild, member.id, TRIVIA_WIN_COINS, persist=True)
                    new_lvl = await grant_xp(message.guild, member, TRIVIA_WIN_XP, message.channel, "Cracked the AI Gaming Challenge!")
                    win_embed = neon_embed(
                        "✅ CORRECT ANSWER!",
                        f"{member.mention} nailed the **{q_state['category']}** question!\n"
                        f"**Answer:** {q_state['answer']}\n"
                        f"**AI Judge Note:** {judge_reason}\n"
                        f"**Rewards:** `+{TRIVIA_WIN_XP} XP` (Level {new_lvl}) & **`+{TRIVIA_WIN_COINS} Coins`** 🏆",
                        color=0x34D399,
                        target_user=member,
                    )
                    await message.reply(embed=win_embed)

    # 3) Moderation rules
    if not is_staff:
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
            now = time.time()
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
#   9. COMMANDS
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


# ---------- Shop ----------
@bot.command(name="shop_active")
@is_server_owner()
async def shop_active(ctx):
    await ctx.send(embed=build_shop_embed(), view=RoleShopView())


@bot.command(name="shop", aliases=["store"])
@commands.guild_only()
async def shop(ctx):
    await ctx.send(embed=build_shop_embed(), view=RoleShopView())


# ---------- Economy ----------
@bot.command(aliases=["bal", "coins"])
@commands.guild_only()
async def wallet(ctx, member: discord.Member = None):
    target = member or ctx.author
    bal = get_balance(ctx.guild, target.id)
    embed = neon_embed(
        "🪙 Neon Wallet Balance",
        f"**Member:** {target.mention}\n**Balance:** **`{format_coins(bal)}` Coins**",
        color=0xFBBF24,
        target_user=target,
    )
    await ctx.send(embed=embed)


@bot.command(name="daily", aliases=["claim"])
@commands.guild_only()
async def daily(ctx):
    key = (ctx.guild.id, ctx.author.id)
    now = time.time()
    info = daily_data.get(key, {"ts": 0, "streak": 0})
    since = now - info["ts"]

    if since < 86400:
        left = int(86400 - since)
        h, r = divmod(left, 3600)
        m, _ = divmod(r, 60)
        await ctx.send(
            embed=neon_embed(
                "⏳ Daily Already Claimed",
                f"Come back in **`{h}h {m}m`**.\n🔥 Current streak: **{info['streak']}** day(s)",
                0xF59E0B,
                ctx.author,
            )
        )
        return

    streak = info["streak"] + 1 if since < 172800 and info["streak"] > 0 else 1
    reward = DAILY_BASE + DAILY_STREAK_BONUS * (min(streak, DAILY_STREAK_CAP) - 1)
    daily_data[key] = {"ts": now, "streak": streak}
    add_coins(ctx.guild, ctx.author.id, reward, persist=True)

    embed = neon_embed(
        "🎁 Daily Reward Claimed!",
        f"{ctx.author.mention} received **`{format_coins(reward)}` coins**!",
        0x34D399,
        ctx.author,
    )
    embed.add_field(name="🔥 Streak", value=f"**{streak}** day(s)", inline=True)
    embed.add_field(name="🪙 Balance", value=f"`{format_coins(get_balance(ctx.guild, ctx.author.id))}`", inline=True)
    embed.add_field(
        name="📈 Tomorrow",
        value=f"`{format_coins(DAILY_BASE + DAILY_STREAK_BONUS * (min(streak + 1, DAILY_STREAK_CAP) - 1))}` coins",
        inline=True,
    )
    await ctx.send(embed=embed)


@bot.command(name="profile")
@commands.guild_only()
async def profile(ctx, member: discord.Member = None):
    target = member or ctx.author
    xp = user_xp[(ctx.guild.id, target.id)]
    lvl = level_from_xp(xp)
    bal = get_balance(ctx.guild, target.id)
    base, nxt = xp_for_level(lvl), xp_for_level(lvl + 1)
    streak = daily_data.get((ctx.guild.id, target.id), {}).get("streak", 0)
    warns = len(warn_data.get((ctx.guild.id, target.id), []))

    embed = neon_embed("🪪 Neon Player Profile", color=0xD946EF, target_user=target)
    embed.add_field(name="🪙 Coins", value=f"**`{format_coins(bal)}`**", inline=True)
    embed.add_field(name="🌟 Level", value=f"**Level {lvl}**", inline=True)
    embed.add_field(name="🏅 XP Rank", value=f"**#{get_rank_position(ctx.guild, target.id)}**", inline=True)
    embed.add_field(
        name="⭐ XP Progress",
        value=f"`{progress_bar(xp - base, nxt - base)}` {format_coins(xp - base)}/{format_coins(nxt - base)}",
        inline=False,
    )
    embed.add_field(name="🔥 Daily Streak", value=f"**{streak}** day(s)", inline=True)
    if is_owner_or_staff(ctx.author, ctx.guild):
        embed.add_field(name="⚠️ Warnings", value=f"**{warns}**", inline=True)
    embed.add_field(name="🆔 User ID", value=f"`{target.id}`", inline=True)
    await ctx.send(embed=embed)


@bot.command(name="rank", aliases=["level", "xp"])
@commands.guild_only()
async def rank(ctx, member: discord.Member = None):
    target = member or ctx.author
    xp = user_xp[(ctx.guild.id, target.id)]
    lvl = level_from_xp(xp)
    base, nxt = xp_for_level(lvl), xp_for_level(lvl + 1)
    pct = int(100 * (xp - base) / max(nxt - base, 1))
    embed = neon_embed(
        f"⭐ Level {lvl} • Rank #{get_rank_position(ctx.guild, target.id)}",
        f"`{progress_bar(xp - base, nxt - base, 18)}` **{pct}%**\n"
        f"**{format_coins(xp - base)}** / **{format_coins(nxt - base)}** XP to Level {lvl + 1}\n"
        f"Total XP: **{format_coins(xp)}**",
        0x00F5FF,
        target,
    )
    await ctx.send(embed=embed)


@bot.command(name="leaderboard", aliases=["lb", "top"])
@commands.guild_only()
async def leaderboard(ctx, mode: str = "coins"):
    mode = mode.lower()
    by_xp = mode in ("xp", "level", "levels", "lvl")
    source = user_xp if by_xp else wallet_balances
    entries = [(uid, val) for (gid, uid), val in source.items() if gid == ctx.guild.id and uid != ctx.guild.owner_id and val > 0]
    entries.sort(key=lambda x: x[1], reverse=True)
    title = "🏆 XP Leaderboard" if by_xp else "🏆 Coin Leaderboard"
    if not entries:
        await ctx.send(embed=neon_embed(title, "No records yet. Start chatting to earn coins and XP!", 0xFBBF24, ctx.author))
        return
    medals = ["🥇", "🥈", "🥉"]
    lines = []
    for idx, (uid, val) in enumerate(entries[:10], 1):
        m = ctx.guild.get_member(uid)
        name = m.mention if m else f"`User {uid}`"
        badge = medals[idx - 1] if idx <= 3 else f"**{idx}.**"
        if by_xp:
            lines.append(f"{badge} {name} — **Level {level_from_xp(val)}** *({format_coins(val)} XP)*")
        else:
            lines.append(f"{badge} {name} — **`{format_coins(val)}`** 🪙 *(Lvl {level_from_xp(user_xp[(ctx.guild.id, uid)])})*")
    embed = neon_embed(title, "\n".join(lines), 0xFBBF24, ctx.author)
    embed.add_field(name="📌 Your Position", value=f"**#{get_rank_position(ctx.guild, ctx.author.id, 'xp' if by_xp else 'coins')}**", inline=True)
    embed.add_field(name="🔀 Switch", value="`!lb coins` • `!lb xp`", inline=True)
    await ctx.send(embed=embed)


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


# ---------- Casino ----------
def validate_bet(ctx, bet: int) -> str | None:
    bal = get_balance(ctx.guild, ctx.author.id)
    if bet < MIN_BET:
        return f"Minimum bet is **`{MIN_BET}`** coins."
    if bet > MAX_BET:
        return f"Maximum bet is **`{format_coins(MAX_BET)}`** coins."
    if bet > bal:
        return f"Not enough coins! Balance: **`{format_coins(bal)}`**."
    return None


@bot.command(name="slots", aliases=["slot"])
@commands.guild_only()
@commands.cooldown(1, 5, commands.BucketType.user)
async def slots(ctx, bet: int):
    err = validate_bet(ctx, bet)
    if err:
        await ctx.send(embed=neon_embed("🎰 Slots", f"❌ {err}", 0xEF4444, ctx.author))
        ctx.command.reset_cooldown(ctx)
        return

    reels = random.choices(SLOT_SYMBOLS, weights=SLOT_WEIGHTS, k=3)
    if len(set(reels)) == 1:
        mult = 10 if reels[0] in ("💎", "7️⃣") else 5
        outcome = "🎉 **JACKPOT!**"
    elif len(set(reels)) == 2:
        mult = 1.5
        outcome = "✨ **Nice pair!**"
    else:
        mult = 0
        outcome = "💀 **No match.**"

    payout = int(bet * mult)
    delta = payout - bet
    add_coins(ctx.guild, ctx.author.id, delta, persist=True)
    color = 0x34D399 if delta > 0 else 0xEF4444
    embed = neon_embed(
        "🎰 NEON SLOTS",
        f"┃ {' ┃ '.join(reels)} ┃\n\n{outcome}\n"
        f"**Bet:** `{format_coins(bet)}`  •  **Payout:** `{format_coins(payout)}` (x{mult})\n"
        f"**Net:** `{'+' if delta >= 0 else ''}{format_coins(delta)}` 🪙\n"
        f"**Balance:** `{format_coins(get_balance(ctx.guild, ctx.author.id))}`",
        color,
        ctx.author,
    )
    await ctx.send(embed=embed)


@bot.command(name="coinflip", aliases=["cf", "flip"])
@commands.guild_only()
@commands.cooldown(1, 5, commands.BucketType.user)
async def coinflip(ctx, side: str, bet: int):
    side = side.lower()
    if side in ("h", "head"):
        side = "heads"
    if side in ("t", "tail"):
        side = "tails"
    if side not in ("heads", "tails"):
        await ctx.send("❌ Choose `heads` or `tails`. Example: `!coinflip heads 500`")
        ctx.command.reset_cooldown(ctx)
        return
    err = validate_bet(ctx, bet)
    if err:
        await ctx.send(embed=neon_embed("🪙 Coinflip", f"❌ {err}", 0xEF4444, ctx.author))
        ctx.command.reset_cooldown(ctx)
        return

    result = random.choice(["heads", "tails"])
    won = result == side
    add_coins(ctx.guild, ctx.author.id, bet if won else -bet, persist=True)
    embed = neon_embed(
        "🪙 COINFLIP",
        f"The coin landed on **{result.upper()}**!\n"
        f"{'🎉 **You won!**' if won else '💀 **You lost.**'}\n"
        f"**Bet:** `{format_coins(bet)}`  •  **Net:** `{'+' if won else '-'}{format_coins(bet)}` 🪙\n"
        f"**Balance:** `{format_coins(get_balance(ctx.guild, ctx.author.id))}`",
        0x34D399 if won else 0xEF4444,
        ctx.author,
    )
    await ctx.send(embed=embed)


# ---------- Gemini / owner setup ----------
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
@commands.cooldown(1, 6, commands.BucketType.user)
async def ai_ask(ctx, *, question: str = None):
    if not question:
        await ctx.send("❌ Usage: `!ai <your question>`")
        ctx.command.reset_cooldown(ctx)
        return
    gid = ctx.guild.id if ctx.guild else None
    if not get_guild_api_key(gid):
        await ctx.send("⚠️ Server owner must run `!api <KEY>` first.")
        return
    async with ctx.typing():
        answer, err = await call_gemini_async(
            question,
            system_instruction="You are Safi Guard AI. Answer clearly and concisely.",
            guild_id=gid,
            return_error=True,
        )
    if not answer:
        await ctx.send(f"⚠️ AI Error: `{err}`")
        return
    embed = neon_embed("⚡ Safi Guard • Gemini AI", color=0x00F5FF, target_user=ctx.author)
    embed.add_field(name="❓ Question", value=question[:500], inline=False)
    embed.add_field(name="💡 Answer", value=answer[:1000], inline=False)
    if len(answer) > 1000:
        embed.add_field(name="…", value=answer[1000:2000], inline=False)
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
    await ctx.send(embed=neon_embed("🌟 Level-Up Channel Set", f"Level-up alerts will post in {ctx.channel.mention}.", 0x34D399, ctx.author))


@bot.command(name="setwelcome")
@is_server_owner()
async def setwelcome(ctx):
    welcome_channels[ctx.guild.id] = ctx.channel.id
    save_persistent_data()
    await ctx.send(embed=neon_embed("👋 Welcome Channel Set", f"New members will be greeted in {ctx.channel.mention}.", 0x00F5FF, ctx.author))


@bot.command(name="welcome_off")
@is_server_owner()
async def welcome_off(ctx):
    welcome_channels.pop(ctx.guild.id, None)
    save_persistent_data()
    await ctx.send(embed=neon_embed("👋 Welcome Cards Disabled", "Welcome messages are now off.", 0xF59E0B, ctx.author))


@bot.command(name="antilink")
@is_server_owner()
async def antilink(ctx):
    if ctx.guild.id in antilink_guilds:
        antilink_guilds.discard(ctx.guild.id)
        state = "🔴 **OFF**"
    else:
        antilink_guilds.add(ctx.guild.id)
        state = "🟢 **ON**"
    save_persistent_data()
    await ctx.send(embed=neon_embed("🚫 Anti-Link Protection", f"Status: {state}\nStaff and owner are always exempt.", 0x00F5FF, ctx.author))


@bot.command()
@is_server_owner()
async def question_bot(ctx):
    question_channels.add(ctx.channel.id)
    save_persistent_data()
    await ctx.send(
        embed=neon_embed("🎮 AI Gaming Trivia Activated", f"Unique Minecraft, Vectaria.io & Streamer questions drop in {ctx.channel.mention} every 2 hours!", 0xD946EF, ctx.author)
    )
    await post_hard_question(ctx.channel)


@bot.command()
@is_server_owner()
async def question_stop(ctx):
    question_channels.discard(ctx.channel.id)
    active_questions.pop(ctx.channel.id, None)
    save_persistent_data()
    await ctx.send(embed=neon_embed("🛑 Trivia Stopped", "No more questions will be posted in this channel.", 0xF59E0B, ctx.author))


# ---------- Tic-Tac-Toe ----------
WIN_COMBOS = [(0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6), (1, 4, 7), (2, 5, 8), (0, 4, 8), (2, 4, 6)]


def check_ttt_winner(board):
    for a, b, c in WIN_COMBOS:
        if board[a] != " " and board[a] == board[b] == board[c]:
            return board[a]
    return "DRAW" if " " not in board else None


def ttt_ai_move(board) -> int:
    empty = [i for i, c in enumerate(board) if c == " "]
    for mark in ("O", "X"):  # win first, then block
        for a, b, c in WIN_COMBOS:
            line = [board[a], board[b], board[c]]
            if line.count(mark) == 2 and line.count(" ") == 1:
                return (a, b, c)[line.index(" ")]
    if 4 in empty:
        return 4
    return random.choice(empty)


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
            pick = ttt_ai_move(view.board)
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


# ---------- Info ----------
@bot.command(name="help", aliases=["commands", "cmds"])
async def help_cmd(ctx):
    await ctx.send(embed=build_help_embed(None, ctx.author), view=HelpView(ctx.author))


@bot.command(aliases=["info", "status"])
async def about(ctx):
    up = int(time.time() - START_TIME)
    d, r = divmod(up, 86400)
    h, r = divmod(r, 3600)
    m, s = divmod(r, 60)
    embed = neon_embed("⚡ Safi Guard • Neon AI Economy & Security", "Online & protecting the server", 0x00F5FF, ctx.author)
    embed.add_field(name="⏱️ Uptime", value=f"`{d}d {h}h {m}m {s}s`", inline=True)
    embed.add_field(name="🏓 Ping", value=f"`{round(bot.latency * 1000)}ms`", inline=True)
    embed.add_field(name="🧠 AI", value=f"`{GEMINI_MODEL}`", inline=True)
    embed.add_field(name="🌐 Servers", value=f"`{len(bot.guilds)}`", inline=True)
    embed.add_field(name="👥 Members", value=f"`{sum((g.member_count or 0) for g in bot.guilds):,}`", inline=True)
    embed.add_field(name="📜 Commands", value=f"`{len(COMMAND_USAGE)}`", inline=True)
    await ctx.send(embed=embed)


@bot.command(name="userinfo", aliases=["whois", "ui"])
@commands.guild_only()
async def userinfo(ctx, member: discord.Member = None):
    target = member or ctx.author
    roles = [r.mention for r in reversed(target.roles) if r != ctx.guild.default_role]
    embed = neon_embed("👤 User Information", color=target.color.value or 0x00F5FF, target_user=target)
    embed.add_field(name="🆔 ID", value=f"`{target.id}`", inline=True)
    embed.add_field(name="📅 Created", value=discord.utils.format_dt(target.created_at, "R"), inline=True)
    embed.add_field(name="📥 Joined", value=discord.utils.format_dt(target.joined_at, "R") if target.joined_at else "Unknown", inline=True)
    embed.add_field(name="🌟 Level", value=f"**{get_level(ctx.guild, target.id)}**", inline=True)
    embed.add_field(name="🏅 Top Role", value=target.top_role.mention, inline=True)
    embed.add_field(name=f"🎭 Roles ({len(roles)})", value=(" ".join(roles[:12]) + (" …" if len(roles) > 12 else "")) or "None", inline=False)
    await ctx.send(embed=embed)


@bot.command(name="serverinfo", aliases=["si", "guildinfo"])
@commands.guild_only()
async def serverinfo(ctx):
    g = ctx.guild
    bots = sum(1 for m in g.members if m.bot)
    embed = neon_embed(f"🌐 {g.name}", color=0xD946EF)
    if g.icon:
        embed.set_thumbnail(url=g.icon.url)
    embed.add_field(name="👑 Owner", value=f"<@{g.owner_id}>", inline=True)
    embed.add_field(name="📅 Created", value=discord.utils.format_dt(g.created_at, "R"), inline=True)
    embed.add_field(name="🆔 ID", value=f"`{g.id}`", inline=True)
    embed.add_field(name="👥 Members", value=f"`{g.member_count:,}` (`{bots}` bots)", inline=True)
    embed.add_field(name="💬 Channels", value=f"`{len(g.text_channels)}` text • `{len(g.voice_channels)}` voice", inline=True)
    embed.add_field(name="🎭 Roles", value=f"`{len(g.roles)}`", inline=True)
    embed.add_field(name="🚀 Boosts", value=f"`{g.premium_subscription_count}` (Tier {g.premium_tier})", inline=True)
    embed.add_field(name="🚫 Anti-Link", value="🟢 ON" if g.id in antilink_guilds else "🔴 OFF", inline=True)
    await ctx.send(embed=embed)


@bot.command(name="avatar", aliases=["av", "pfp"])
async def avatar(ctx, member: discord.Member = None):
    target = member or ctx.author
    embed = neon_embed(f"🖼️ {target.display_name}'s Avatar", color=0x00F5FF)
    embed.set_image(url=target.display_avatar.with_size(1024).url)
    await ctx.send(embed=embed)


# ---------- Moderation ----------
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
    await ctx.send(embed=neon_embed(f"🔨 Banned Users ({len(bans)})", "\n".join(lines)[:4000], 0xEF4444, ctx.author))


@bot.command()
@commands.has_permissions(kick_members=True)
async def kick(ctx, member: discord.Member, *, reason="Violated rules"):
    ok, diag = can_bot_moderate_member(ctx.guild, member)
    if not ok:
        await ctx.send(embed=neon_embed("❌ Cannot Kick", diag, 0xEF4444, member))
        return
    await member.kick(reason=f"{reason} | By {ctx.author}")
    await ctx.send(embed=neon_embed("👢 Member Kicked", f"{member.mention} kicked.\n**Reason:** `{reason}`", 0xF59E0B, member))
    await send_security_log(ctx.guild, "👢 Member Kicked", f"**User:** {member.mention}\n**By:** {ctx.author.mention}\n**Reason:** `{reason}`", 0xF59E0B, member)


@bot.command()
@commands.has_permissions(moderate_members=True)
async def timeout(ctx, member: discord.Member, minutes: int = 60, *, reason="Timed out"):
    ok, diag = can_bot_moderate_member(ctx.guild, member)
    if not ok:
        await ctx.send(embed=neon_embed("❌ Cannot Timeout", diag, 0xEF4444, member))
        return
    minutes = max(1, min(minutes, 40320))  # Discord max: 28 days
    until = discord.utils.utcnow() + datetime.timedelta(minutes=minutes)
    await member.timeout(until, reason=reason)
    await ctx.send(embed=neon_embed("⏳ Member Timed Out", f"{member.mention} timed out for **`{minutes}`m**.\n**Reason:** `{reason}`", 0xD946EF, member))
    await send_security_log(ctx.guild, "⏳ Member Timed Out", f"**User:** {member.mention}\n**By:** {ctx.author.mention}\n**Duration:** `{minutes}m`", 0xD946EF, member)


@bot.command(name="warn")
@commands.has_permissions(moderate_members=True)
async def warn(ctx, member: discord.Member, *, reason="No reason provided"):
    if member.bot or member.id == ctx.author.id:
        await ctx.send("❌ You cannot warn bots or yourself.")
        return
    if is_owner_or_staff(member, ctx.guild) and ctx.author.id != ctx.guild.owner_id:
        await ctx.send("❌ You cannot warn another staff member.")
        return
    key = (ctx.guild.id, member.id)
    warn_data[key].append({"reason": reason[:200], "by": ctx.author.id, "ts": int(time.time())})
    count = len(warn_data[key])
    save_persistent_data()

    embed = neon_embed(
        "⚠️ Member Warned",
        f"{member.mention} has been warned.\n**Reason:** `{reason}`\n**Warnings:** `{count}/{WARN_LIMIT}`",
        0xF59E0B,
        member,
    )
    await ctx.send(embed=embed)
    await send_security_log(
        ctx.guild, "⚠️ Member Warned",
        f"**User:** {member.mention} (`{member.id}`)\n**By:** {ctx.author.mention}\n**Reason:** `{reason}`\n**Total:** `{count}/{WARN_LIMIT}`",
        0xF59E0B, member,
    )

    if count >= WARN_LIMIT:
        ok, diag = can_bot_moderate_member(ctx.guild, member)
        if not ok:
            await send_security_log(ctx.guild, "⚠️ AUTO-TIMEOUT SKIPPED", f"{member.mention}: {diag}", 0xF59E0B, member)
            return
        try:
            until = discord.utils.utcnow() + datetime.timedelta(minutes=WARN_TIMEOUT_MINUTES)
            await member.timeout(until, reason=f"Reached {WARN_LIMIT} warnings")
            warn_data[key].clear()
            save_persistent_data()
            await ctx.send(embed=neon_embed(
                "⏳ AUTO-TIMEOUT",
                f"{member.mention} reached **{WARN_LIMIT} warnings** and was timed out for **{WARN_TIMEOUT_MINUTES // 60}h**. Warnings reset.",
                0xD946EF, member,
            ))
        except discord.Forbidden:
            pass


@bot.command(name="warnings", aliases=["warns"])
@commands.guild_only()
async def warnings(ctx, member: discord.Member = None):
    target = member or ctx.author
    if target.id != ctx.author.id and not is_owner_or_staff(ctx.author, ctx.guild):
        await ctx.send("❌ Only staff can view other members' warnings.")
        return
    items = warn_data.get((ctx.guild.id, target.id), [])
    if not items:
        await ctx.send(embed=neon_embed("✅ Clean Record", f"{target.mention} has no warnings.", 0x34D399, target))
        return
    lines = [
        f"**{i}.** `{w['reason']}` — <@{w['by']}> • <t:{w['ts']}:R>"
        for i, w in enumerate(items[-10:], 1)
    ]
    await ctx.send(embed=neon_embed(f"⚠️ Warnings ({len(items)}/{WARN_LIMIT})", "\n".join(lines), 0xF59E0B, target))


@bot.command(name="clearwarns", aliases=["resetwarns"])
@commands.has_permissions(moderate_members=True)
async def clearwarns(ctx, member: discord.Member):
    warn_data[(ctx.guild.id, member.id)].clear()
    save_persistent_data()
    await ctx.send(embed=neon_embed("🧽 Warnings Cleared", f"All warnings for {member.mention} were removed.", 0x34D399, member))
    await send_security_log(ctx.guild, "🧽 Warnings Cleared", f"**User:** {member.mention}\n**By:** {ctx.author.mention}", 0x34D399, member)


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


# ==========================================================
#   10. ERROR HANDLING
# ==========================================================
@bot.event
async def on_command_error(ctx, error):
    error = getattr(error, "original", error)

    if isinstance(error, commands.CommandNotFound):
        inv = (ctx.invoked_with or "").lower().strip()
        if not inv:
            return
        all_names = list(COMMAND_USAGE.keys())
        matches = list(dict.fromkeys([n for n in all_names if n.startswith(inv)] + difflib.get_close_matches(inv, all_names, n=5, cutoff=0.35)))
        if matches:
            desc = "\n".join(f"• `{COMMAND_USAGE[m][0]}` — {COMMAND_USAGE[m][1]}" for m in matches[:5])
            await ctx.send(embed=neon_embed(f"🔎 Suggestions for `!{inv}`", desc, 0x00F5FF, ctx.author), delete_after=12)
    elif isinstance(error, commands.MissingPermissions):
        await ctx.send(embed=neon_embed("❌ Permission Denied", "Staff only command.", 0xEF4444, ctx.author))
    elif isinstance(error, commands.CommandOnCooldown):
        await ctx.send(
            embed=neon_embed("⏱️ Slow Down", f"Try again in **`{error.retry_after:.1f}s`**.", 0xF59E0B, ctx.author),
            delete_after=6,
        )
    elif isinstance(error, (commands.MissingRequiredArgument, commands.BadArgument)):
        usage = COMMAND_USAGE.get(ctx.command.name if ctx.command else "", None)
        hint = f"Correct usage: `{usage[0]}`" if usage else "Check `!help` for the right usage."
        await ctx.send(embed=neon_embed("❌ Invalid Input", hint, 0xEF4444, ctx.author), delete_after=10)
    elif isinstance(error, commands.NoPrivateMessage):
        await ctx.send("❌ This command only works inside a server.")
    elif isinstance(error, commands.CheckFailure):
        pass  # owner-only check already replied
    else:
        print(f"⚠️ Unhandled command error in {getattr(ctx.command, 'name', '?')}: {error!r}")


if __name__ == "__main__":
    load_persistent_data()
    keep_alive()
    time.sleep(2)
    token = os.getenv("DISCORD_TOKEN", "").strip()
    if token:
        bot.run(token)
    else:
        print("❌ ERROR: DISCORD_TOKEN missing!")
