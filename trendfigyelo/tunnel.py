"""Tartalék nyilvános link, ha a Gradio megosztó szervere (gradio.live) nem érhető el: Cloudflare „quick tunnel”
(`cloudflared`, fiók nélkül, `https://….trycloudflare.com`). A felületet ugyanúgy a jelszó védi; a link a Colab-
munkamenet végéig (vagy az alagút leállításáig) él. A Cloudflare a quick tunnelre nem vállal rendelkezésre állást:
tesztre és bemutatóra való.
"""
import os
import queue
import re
import stat
import subprocess
import threading
import urllib.request

CLOUDFLARED_URL = "https://github.com/cloudflare/cloudflared/releases/latest/download/cloudflared-linux-amd64"
URL_RE = re.compile(r"https://(?!api\.)[-a-z0-9]+\.trycloudflare\.com")   # az api.… cím a hibaüzenetben szerepel
_PROCS = []          # a futó alagutak (újraindításkor leállítjuk őket)


def find_url(lines):
    """Az első trycloudflare-cím a cloudflared kimenetének soraiból, vagy None."""
    for line in lines:
        m = URL_RE.search(line)
        if m:
            return m.group(0)
    return None


def _binary(path="/tmp/cloudflared"):
    if not os.path.exists(path):
        urllib.request.urlretrieve(CLOUDFLARED_URL, path)
        os.chmod(path, os.stat(path).st_mode | stat.S_IEXEC)
    return path


def stop_tunnels():
    while _PROCS:
        p = _PROCS.pop()
        try:
            p.terminate()
        except Exception:
            pass


def start_tunnel(port, timeout=45, popen=subprocess.Popen, binary=_binary):
    """Cloudflare quick tunnel a helyi porthoz; visszaadja a nyilvános címet, vagy None (pl. nincs hálózat)."""
    stop_tunnels()
    try:
        proc = popen([binary(), "tunnel", "--url", f"http://127.0.0.1:{int(port)}", "--no-autoupdate"],
                     stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    except Exception as exc:
        print(f"  (A Cloudflare-alagút nem indult el: {exc})")
        return None
    _PROCS.append(proc)
    lines = queue.Queue()

    def pump():                                  # a kimenetet végig olvassuk, különben a cső megtelik és megáll
        for line in proc.stdout:
            lines.put(line)
    threading.Thread(target=pump, daemon=True).start()
    seen = []
    try:
        while True:
            seen.append(lines.get(timeout=timeout))
            url = find_url(seen[-1:])
            if url:
                return url
            if "failed to request quick tunnel" in seen[-1].lower():
                print(f"  (A Cloudflare-alagút nem jött létre: {seen[-1].strip()})")
                stop_tunnels()
                return None
    except queue.Empty:
        print("  (A Cloudflare-alagút nem adott címet időben.)")
        return None
