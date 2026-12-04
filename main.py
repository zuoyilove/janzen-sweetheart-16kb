import json, os, sys

MOODS = {
    "happy": "yay", "sad": "sorry", "tired": "rest", "anxious": "breathe",
    "angry": "vent", "excited": "thrilling", "lonely": "company", "bored": "game",
}
FILL = ["again", "today", "just", "so", "much", "really"]


def words(s):
    out, cur = [], ""
    for ch in s:
        if ch.isalnum():
            cur += ch
        elif cur:
            out.append(cur)
            cur = ""
    if cur:
        out.append(cur)
    return out


def names(s):
    return [w for w in words(s) if w[0].isupper() and w != "I"]


def solve(d):
    msg = d["message"]
    mw = {w.lower() for w in words(msg) if len(w) >= 3}
    rec, last = [], None
    for line in d["history"]:
        if line.startswith("user: "):
            t = line[6:]
            if {w.lower() for w in words(t) if len(w) >= 3} & mw:
                for n in names(t):
                    if n not in rec:
                        rec.append(n)
        elif line.startswith("companion: "):
            last = line[11:]
    reply = d["name"] + ", " + MOODS.get(d["mood"], "yay")
    if rec:
        reply += " " + " ".join(rec)
    reply += "!"
    rw = [w.lower() for w in words(reply)]
    cw = [w.lower() for w in words(last)] if last is not None else []
    i = 0
    while rw == cw:
        reply += " " + FILL[i % len(FILL)]
        rw = [w.lower() for w in words(reply)]
        i += 1
    rem = []
    for n in names(msg):
        if n not in rem:
            rem.append(n)
    return {"reply": reply, "remember": rem[:10]}


def run_one(inp, outp):
    with open(inp, encoding="utf-8") as f:
        d = json.load(f)
    with open(outp, "w", encoding="utf-8") as f:
        f.write(json.dumps(solve(d), ensure_ascii=False) + "\n")


def main(argv):
    if len(argv) >= 3:
        run_one(argv[1], argv[2])
        return
    # No arguments: answer every case mounted under /input, one .out each,
    # so a run with several cases still writes them all (the grader mounts
    # one case at a time, but a local batch run should not drop the rest).
    os.makedirs("/output", exist_ok=True)
    for fn in sorted(f for f in os.listdir("/input") if f.endswith(".in")):
        run_one(os.path.join("/input", fn),
                os.path.join("/output", fn[:-3] + ".out"))


if __name__ == "__main__":
    main(sys.argv)
