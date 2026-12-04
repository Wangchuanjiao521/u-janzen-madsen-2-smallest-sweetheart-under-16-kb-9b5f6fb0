import json
import os
import re

MOOD_WORDS = {
    "happy": "yay",
    "sad": "sorry",
    "tired": "rest",
    "anxious": "breathe",
    "angry": "vent",
    "excited": "woohoo",
    "lonely": "beside",
    "bored": "game",
}


def words(text):
    return re.findall(r"[^\W_]+", text)


def proper_names(text):
    return [w for w in words(text) if w != "I" and w[0].isupper()]


def solve(case):
    """Build the companion reply and the names worth remembering."""
    name = case["name"]
    message = case["message"]
    history = case["history"]
    message_words = {w.lower() for w in words(message) if len(w) >= 3}

    recalled = []
    for line in history:
        if not line.startswith("user: "):
            continue
        body = line[6:]
        if any(len(w) >= 3 and w.lower() in message_words for w in words(body)):
            for found in proper_names(body):
                if found not in recalled:
                    recalled.append(found)

    reply = f"{name}, {MOOD_WORDS[case['mood']]} now."
    if recalled:
        reply += " I remember " + " ".join(recalled) + "."

    previous = None
    for line in history:
        if line.startswith("companion: "):
            previous = line[11:]

    if len(reply) > 400:
        reply = name + " " + MOOD_WORDS[case["mood"]] + (" " + " ".join(recalled) if recalled else "")

    while previous is not None and [w.lower() for w in words(reply)] == [w.lower() for w in words(previous)]:
        reply = reply[:-1] + " now." if reply.endswith(".") else reply + " now"

    mentioned = []
    for found in proper_names(message):
        if found not in mentioned:
            mentioned.append(found)

    remember = []
    current = ""
    for found in mentioned:
        if current and len(current) + 1 + len(found) > 100:
            remember.append(current)
            current = found
        else:
            current = (current + " " + found).strip()
    if current:
        remember.append(current)

    return {"reply": reply, "remember": remember}


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    for filename in sorted(os.listdir(input_dir)):
        if not filename.endswith(".in"):
            continue
        with open(os.path.join(input_dir, filename), encoding="utf-8") as handle:
            case = json.load(handle)
        output_path = os.path.join(output_dir, filename[:-3] + ".out")
        with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(json.dumps(solve(case), ensure_ascii=False, separators=(",", ":")) + "\n")


if __name__ == "__main__":
    main()
