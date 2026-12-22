import os, sys, json, time, urllib.request, urllib.error

TOKEN = os.environ["DISCORD_TOKEN"]
CHANNEL = os.environ["CHANNEL_ID"]
MESSAGE = os.environ.get("MESSAGE", "halo")
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) discord/1.0.9 Chrome/120.0.0.0 "
      "Electron/28.0.0 Safari/537.36")

def send(text):
    req = urllib.request.Request(
        f"https://discord.com/api/v9/channels/{CHANNEL}/messages",
        data=json.dumps({"content": text}).encode(),
        headers={"Authorization": TOKEN, "Content-Type": "application/json", "User-Agent": UA},
    )
    try:
        with urllib.request.urlopen(req) as r:
            return r.status
    except urllib.error.HTTPError as e:
        body = e.read().decode()
        print(f"HTTP {e.code}: {body}", file=sys.stderr)
        if e.code == 429:
            wait = json.loads(body).get("retry_after", 5)
            time.sleep(float(wait) + 1)
        return e.code

if __name__ == "__main__":
    print(send(MESSAGE))
