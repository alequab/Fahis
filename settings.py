"""Remember the user's choices in one small file, such as the language and whether drives record by themselves."""
import json
import os
import secrets

from paths import DATA_HOME

FILE = DATA_HOME / "settings.json"


def load():
    try:
        saved = json.loads(FILE.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}
    return saved if isinstance(saved, dict) else {}


def save(**changes):
    """Change some settings and keep the rest. None removes a setting."""
    kept = {name: value for name, value in {**load(), **changes}.items() if value is not None}
    FILE.parent.mkdir(parents=True, exist_ok=True)
    temporary = FILE.with_suffix(".tmp")
    temporary.write_text(json.dumps(kept, ensure_ascii=False), encoding="utf-8")
    os.replace(temporary, FILE)


def secret():
    """A random value made once on this laptop and kept, for marks that nobody else can work back to what they stand for."""
    kept = load().get("secret")
    if not isinstance(kept, str) or not kept:
        kept = secrets.token_hex(16)
        save(secret=kept)
    return kept
