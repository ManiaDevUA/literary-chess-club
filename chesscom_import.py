"""Read-only import of public Chess.com profile information."""
from __future__ import annotations

import base64
import json
import re
from urllib.error import HTTPError, URLError
from urllib.parse import unquote, urlparse
from urllib.request import Request, urlopen

PUBAPI = "https://api.chess.com/pub"
USER_AGENT = "LocalChessProject/2.1 (public profile import; standalone app)"
RATING_ENDPOINTS = {
    "rapid": "chess_rapid",
    "blitz": "chess_blitz",
    "bullet": "chess_bullet",
    "daily": "chess_daily",
}
RATING_LABELS = {
    "rapid": "Rapid",
    "blitz": "Blitz",
    "bullet": "Bullet",
    "daily": "Daily",
    "fide": "FIDE",
}


def normalize_username(value: str) -> str:
    """Accept a Chess.com member URL or a plain username; reject other hosts."""
    raw = str(value or "").strip()
    if not raw:
        raise ValueError("Вставте посилання на профіль або нік Chess.com.")

    if "://" in raw or raw.lower().startswith(("www.chess.com/", "chess.com/")):
        parsed = urlparse(raw if "://" in raw else "https://" + raw)
        host = (parsed.hostname or "").lower()
        if host not in {"chess.com", "www.chess.com"}:
            raise ValueError("Потрібне посилання саме на chess.com/member/нік.")
        parts = [unquote(part) for part in parsed.path.split("/") if part]
        if len(parts) < 2 or parts[0].lower() != "member":
            raise ValueError("Посилання має містити /member/нік.")
        username = parts[1]
    else:
        username = raw

    username = username.strip()
    if not re.fullmatch(r"[A-Za-z0-9_-]{2,30}", username):
        raise ValueError("Нік має містити 2–30 латинських літер, цифр, дефісів або підкреслень.")
    return username.lower()


def _request_json(url: str) -> dict:
    request = Request(url, headers={
        "User-Agent": USER_AGENT,
        "Accept": "application/json",
    })
    try:
        with urlopen(request, timeout=12) as response:
            content = response.read(2_000_001)
            if len(content) > 2_000_000:
                raise ValueError("Відповідь Chess.com завелика.")
            return json.loads(content.decode("utf-8"))
    except HTTPError as exc:
        if exc.code == 404:
            raise ValueError("Профіль Chess.com не знайдено або він недоступний.") from exc
        if exc.code == 429:
            raise ValueError("Chess.com тимчасово обмежив запити. Спробуйте трохи пізніше.") from exc
        if exc.code == 403:
            raise ValueError("Chess.com відхилив запит до PubAPI. Спробуйте пізніше.") from exc
        raise ValueError(f"Chess.com відповів помилкою HTTP {exc.code}.") from exc
    except URLError as exc:
        raise ValueError("Не вдалося з’єднатися з Chess.com. Перевірте інтернет.") from exc
    except TimeoutError as exc:
        raise ValueError("Chess.com не відповів вчасно.") from exc
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise ValueError("Chess.com повернув некоректні дані профілю.") from exc


def fetch_profile(value: str) -> dict:
    """Fetch profile then ratings sequentially, as PubAPI recommends."""
    username = normalize_username(value)
    profile = _request_json(f"{PUBAPI}/player/{username}")
    actual_username = str(profile.get("username") or username)
    if actual_username.lower() != username:
        raise ValueError("Chess.com повернув інший профіль. Перевірте посилання.")

    # The two calls are deliberately sequential; Chess.com warns against parallel requests.
    stats = _request_json(f"{PUBAPI}/player/{username}/stats")
    ratings: dict[str, int] = {}
    for key, endpoint in RATING_ENDPOINTS.items():
        entry = stats.get(endpoint) or {}
        last = entry.get("last") or {}
        best = entry.get("best") or {}
        rating = last.get("rating") or best.get("rating")
        if isinstance(rating, (int, float)) and 100 <= int(rating) <= 4000:
            ratings[key] = int(rating)
    fide = profile.get("fide")
    if isinstance(fide, (int, float)) and 100 <= int(fide) <= 4000:
        ratings["fide"] = int(fide)

    country_url = str(profile.get("country") or "")
    country_code = ""
    if country_url:
        parsed_country = urlparse(country_url)
        if parsed_country.hostname in {"api.chess.com", "www.chess.com"}:
            match = re.search(r"/country/([A-Za-z]{2})/?$", parsed_country.path)
            if match:
                country_code = match.group(1).upper()
    # This project intentionally does not add or import Russia as a selectable country.
    if country_code == "RU":
        country_code = ""

    avatar_url = str(profile.get("avatar") or "")
    if avatar_url:
        parsed_avatar = urlparse(avatar_url)
        if parsed_avatar.scheme != "https" or parsed_avatar.hostname != "images.chesscomfiles.com":
            avatar_url = ""

    return {
        "username": actual_username,
        "name": actual_username,
        "avatar_url": avatar_url,
        "country": country_code,
        "profile_url": f"https://www.chess.com/member/{username}",
        "ratings": ratings,
    }


def download_avatar_data(avatar_url: str, max_bytes: int = 4 * 1024 * 1024) -> str:
    """Download the public avatar and return a local data URL."""
    if not avatar_url:
        return ""
    parsed = urlparse(avatar_url)
    if parsed.scheme != "https" or parsed.hostname != "images.chesscomfiles.com":
        return ""
    request = Request(avatar_url, headers={"User-Agent": USER_AGENT, "Accept": "image/*"})
    try:
        with urlopen(request, timeout=12) as response:
            final = urlparse(response.geturl())
            if final.scheme != "https" or final.hostname != "images.chesscomfiles.com":
                return ""
            mime = (response.headers.get_content_type() or "").lower()
            if mime not in {"image/jpeg", "image/png", "image/webp", "image/gif"}:
                return ""
            content = response.read(max_bytes + 1)
            if not content or len(content) > max_bytes:
                return ""
            return f"data:{mime};base64," + base64.b64encode(content).decode("ascii")
    except (HTTPError, URLError, TimeoutError, OSError):
        return ""
