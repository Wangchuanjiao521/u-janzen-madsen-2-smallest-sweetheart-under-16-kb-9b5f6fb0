import json
import os
from pathlib import Path

MOODS = {
    "happy": "yay",
    "sad": "hug",
    "tired": "rest",
    "anxious": "breathe",
    "angry": "vent",
    "excited": "woohoo",
    "lonely": "together",
    "bored": "game",
}


def words(text):
    result = []
    current = []
    for char in text:
        if char.isalnum():
            current.append(char)
        elif current:
            result.append("".join(current))
            current = []
    if current:
        result.append("".join(current))
    return result


def names(text):
    result = []
    for word in words(text):
        if word != "I" and word[0].isalpha() and word[0].isupper() and word not in result:
            result.append(word)
    return result


def long_words(text):
    return {word.lower() for word in words(text) if len(word) >= 3}


def recalled_names(history, message):
    message_words = long_words(message)
    result = []
    for line in history:
        if line.startswith("user: "):
            text = line[6:]
            if message_words & long_words(text):
                for name in names(text):
                    if name not in result:
                        result.append(name)
    return result


def previous_reply_words(history):
    for line in reversed(history):
        if line.startswith("companion: "):
            return [word.lower() for word in words(line[11:])]
    return []


def make_reply(name, mood, recalled, previous):
    mood_word = MOODS[mood]
    candidates = []
    for extra in ("", " here", " today", " now", " with you"):
        if recalled:
            candidates.append(f"{name}, {mood_word}{extra}: {', '.join(recalled)}.")
        else:
            candidates.append(f"{name}, {mood_word}{extra}.")
    if recalled:
        candidates.append(f"{name} {mood_word} {' '.join(recalled)}")
    for reply in candidates:
        if len(reply) <= 400 and [word.lower() for word in words(reply)] != previous:
            return reply
    return candidates[-1]


def make_remember(message):
    entries = []
    current = ""
    for name in names(message):
        if current and len(current) + 1 + len(name) > 100:
            entries.append(current)
            current = name
        elif current:
            current = f"{current} {name}"
        else:
            current = name
    if current:
        entries.append(current)
    return entries[:10]


def solve(case):
    history = case.get("history", [])
    reply = make_reply(
        case["name"],
        case["mood"],
        recalled_names(history, case["message"]),
        previous_reply_words(history),
    )
    return {"reply": reply, "remember": make_remember(case["message"])}


def main():
    input_dir = Path(os.environ.get("MAKEFUN_INPUT_DIR", "/input"))
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    for input_path in sorted(input_dir.glob("*.in")):
        case = json.loads(input_path.read_text(encoding="utf-8-sig"))
        output_path = output_dir / f"{input_path.stem}.out"
        output_path.write_text(
            json.dumps(solve(case), ensure_ascii=False) + "\n",
            encoding="utf-8",
        )


if __name__ == "__main__":
    main()
