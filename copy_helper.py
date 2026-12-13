import ctypes
import gzip
import json
import msvcrt
import re
import tempfile
import time
import tkinter
import urllib.request
import webbrowser
from pathlib import Path

USER = "liecrew"
INTERVAL = 1.1
ROOT = Path(__file__).resolve().parent
CACHE = Path(tempfile.gettempdir()) / f"atcoder_{USER}_submissions.json"
API = "https://kenkoooo.com/atcoder/atcoder-api/v3/user/submissions?user={}&from_second={}"


def fetch_submissions():
    if CACHE.exists() and time.time() - CACHE.stat().st_mtime < 86400:
        return json.loads(CACHE.read_text(encoding="utf-8"))
    print("提出一覧を取得中...")
    subs, start = [], 0
    while True:
        req = urllib.request.Request(
            API.format(USER, start),
            headers={"User-Agent": "personal-backup-script", "Accept-Encoding": "gzip"},
        )
        with urllib.request.urlopen(req, timeout=60) as res:
            data = res.read()
            if res.headers.get("Content-Encoding") == "gzip":
                data = gzip.decompress(data)
        page = json.loads(data)
        subs += page
        if len(page) < 500:
            break
        start = max(s["epoch_second"] for s in page) + 1
        time.sleep(1.1)
    CACHE.write_text(json.dumps(subs), encoding="utf-8")
    return subs


def solved(folder):
    names = set()
    for f in (ROOT / folder).glob("*"):
        m = re.match(r"(abc\d+)([ab])", f.name)
        if m:
            names.add(m[1] + m[2])
    return names


def targets(subs):
    latest = {}
    for s in sorted(subs, key=lambda s: s["epoch_second"]):
        if s["result"] == "AC" and re.fullmatch(r"abc\d+_[ab12]", s["problem_id"]):
            latest[s["problem_id"]] = s
    result = []
    for pid, s in sorted(latest.items(), reverse=True):
        contest, letter = pid.split("_")
        letter = {"1": "a", "2": "b"}.get(letter, letter)
        name = contest + letter
        lang = s["language"]
        if lang.startswith("C++"):
            top, ext = "myans_cpp", ".cpp"
        elif "Python" in lang:
            top, ext = "myans_py", ".py"
        else:
            continue
        if name in solved(f"myans_py/{letter}") or name in solved(f"{top}/{letter}"):
            continue
        url = f"https://atcoder.jp/contests/{s['contest_id']}/submissions/{s['id']}"
        result.append((url, ROOT / top / letter / (name + ext)))
    return result


def clipboard():
    tk = tkinter.Tk()
    tk.withdraw()
    try:
        return tk.clipboard_get()
    except tkinter.TclError:
        return ""
    finally:
        tk.destroy()


def copy_count():
    return ctypes.windll.user32.GetClipboardSequenceNumber()


def pressed_key():
    return msvcrt.getwch().lower() if msvcrt.kbhit() else ""


def looks_like_code(text, suffix):
    words = ("main",) if suffix == ".cpp" else ("print", "input", "import", "exit")
    return not text.startswith("http") and any(w in text for w in words)


def wait_for_code(suffix):
    last = copy_count()
    while True:
        time.sleep(0.3)
        key = pressed_key()
        if key in ("s", "q"):
            return key, None
        current = copy_count()
        if current == last and key != "f":
            continue
        code = clipboard()
        if key == "f" and code.strip():
            return "save", code
        if code.strip():
            last = current
            if looks_like_code(code, suffix):
                return "save", code
            print("コードに見えないので保存していません。このまま保存するなら f を押してください。")


def window_title():
    user32 = ctypes.windll.user32
    title = ctypes.create_unicode_buffer(512)
    user32.GetWindowTextW(user32.GetForegroundWindow(), title, 512)
    return title.value


def send_ctrl_w():
    for key, flag in ((0x11, 0), (0x57, 0), (0x57, 2), (0x11, 2)):
        ctypes.windll.user32.keybd_event(key, 0, flag, 0)


def close_tab(url):
    if "#" + url.rsplit("/", 1)[1] in window_title():
        send_ctrl_w()
    else:
        print("タブは閉じていません。")


def main():
    todo = targets(fetch_submissions())
    print(f"未追加: {len(todo)}件")
    print("ブラウザでコピーボタンを押すと保存して次を開きます。(ターミナルで s=飛ばす, q=終了)")
    saved = 0
    opened = None
    try:
        for i, (url, path) in enumerate(todo, 1):
            print(f"\n[{i}/{len(todo)}] {path.relative_to(ROOT)}  {url}")
            if opened is not None:
                time.sleep(max(0, opened + INTERVAL - time.monotonic()))
            opened = time.monotonic()
            webbrowser.open(url)
            action, code = wait_for_code(path.suffix)
            if action == "q":
                break
            if action == "s":
                continue
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(code.replace("\r\n", "\n").rstrip("\n") + "\n", encoding="utf-8")
            saved += 1
            print("保存しました。")
            close_tab(url)
    except KeyboardInterrupt:
        pass
    print(f"\n今回の保存: {saved}件")


if __name__ == "__main__":
    main()
