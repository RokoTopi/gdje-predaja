# Provjera pitanja iz CSV-a (Task 3).
# validate_questions(rows) vraća (valid, errors):
#   valid  - lista ispravnih pitanja (brojevi su pretvoreni u brojeve, true/false u bool)
#   errors - lista poruka, svaka počinje s id-om retka i imenom polja

import re
from urllib.parse import urlparse

# Isto kao BBOX_EXYU u src/config.js. Ako mijenjaš jedno, promijeni i drugo.
BBOX_EXYU = {"west": 13.3, "south": 40.8, "east": 23.1, "north": 46.9}

CATEGORIES = ("geo", "pop", "meme")
ID_PATTERN = re.compile(r"^(geo|pop|meme)-\d{4,}$")
TEXT_MIN, TEXT_MAX = 5, 200


def _to_float(value):
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def _to_bool(value):
    # u CSV-u piše "true" ili "false", a može doći i pravi True/False
    if isinstance(value, bool):
        return value
    text = str(value).strip().lower()
    if text == "true":
        return True
    if text == "false":
        return False
    return None


def _is_http_url(value):
    parsed = urlparse(value)
    return parsed.scheme in ("http", "https") and bool(parsed.netloc)


def check_row(row):
    """Provjeri jedan redak. Vraća (pitanje, greške). Ako ima grešaka, pitanje je None."""
    qid = str(row.get("id") or "").strip()
    name = qid or "(bez id-a)"
    errors = []

    def err(field, msg):
        errors.append(f"{name}: {field}: {msg}")

    if not ID_PATTERN.match(qid):
        err("id", "mora biti kao geo-0001, pop-0001 ili meme-0001")

    text = str(row.get("text") or "").strip()
    if not TEXT_MIN <= len(text) <= TEXT_MAX:
        err("text", f"mora imati {TEXT_MIN}-{TEXT_MAX} znakova (ima {len(text)})")

    place = str(row.get("placeName") or "").strip()
    if not place:
        err("placeName", "ne smije biti prazno")

    lat = _to_float(row.get("lat"))
    lon = _to_float(row.get("lon"))
    if lat is None:
        err("lat", "nije broj")
    elif not BBOX_EXYU["south"] <= lat <= BBOX_EXYU["north"]:
        err("lat", f"{lat} je izvan karte ({BBOX_EXYU['south']}-{BBOX_EXYU['north']})")
    if lon is None:
        err("lon", "nije broj")
    elif not BBOX_EXYU["west"] <= lon <= BBOX_EXYU["east"]:
        err("lon", f"{lon} je izvan karte ({BBOX_EXYU['west']}-{BBOX_EXYU['east']})")

    category = str(row.get("category") or "").strip()
    if category not in CATEGORIES:
        err("category", "mora biti geo, pop ili meme")

    difficulty = str(row.get("difficulty") or "").strip()
    if difficulty not in ("1", "2", "3"):
        err("difficulty", "mora biti 1, 2 ili 3")

    source = str(row.get("source") or "").strip()
    if category != "geo" and not source:
        err("source", "obavezan je za pop i meme pitanja")
    elif source and not _is_http_url(source):
        err("source", "mora biti link koji počinje s http:// ili https://")

    verified = _to_bool(row.get("verified"))
    if verified is None:
        err("verified", "mora biti true ili false")

    # offensive smije biti prazno, onda je false
    offensive_raw = row.get("offensive")
    offensive = False if offensive_raw in (None, "") else _to_bool(offensive_raw)
    if offensive is None:
        err("offensive", "mora biti true ili false")

    if errors:
        return None, errors

    question = {
        "id": qid,
        "text": text,
        "placeName": place,
        "lat": lat,
        "lon": lon,
        "category": category,
        "difficulty": int(difficulty),
        "source": source,
        "verified": verified,
        "offensive": offensive,
    }
    note = str(row.get("note") or "").strip()
    if note:
        question["note"] = note
    return question, []


def validate_questions(rows):
    valid, errors = [], []
    seen_ids = set()
    for row in rows:
        question, row_errors = check_row(row)
        qid = str(row.get("id") or "").strip()
        if qid and qid in seen_ids:
            row_errors.append(f"{qid}: id: već postoji")
            question = None
        seen_ids.add(qid)
        errors.extend(row_errors)
        if question is not None:
            valid.append(question)
    return valid, errors
