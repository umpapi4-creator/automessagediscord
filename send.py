import os, json, time, discord
from discord import app_commands
from discord.ext import tasks

CONFIG = "config.json"

def load():
    try:
        with open(CONFIG) as f: return json.load(f)
    except FileNotFoundError:
        return {"channel_id": "1322777158778617867", "message": "halo", "minutes": 10}

def save():
    with open(CONFIG, "w") as f: json.dump(cfg, f, indent=2)

cfg = load()
last = 0.0
client = discord.Client(intents=discord.Intents.default())
tree = app_commands.CommandTree(client)

@tree.command(name="set", description="ubah setting")
@app_commands.describe(key="channel_id | message | minutes", value="nilai baru")
async def set_cmd(itx: discord.Interaction, key: str, value: str):
    if key not in ("channel_id", "message", "minutes"):
        return await itx.response.send_message("key: channel_id / message / minutes", ephemeral=True)
    cfg[key] = int(value) if key == "minutes" else value
    save()
    await itx.response.send_message(f"`{key}` = `{cfg[key]}`", ephemeral=True)

@tree.command(name="show", description="lihat setting sekarang")
async def show(itx: discord.Interaction):
    await itx.response.send_message(f"```json\n{json.dumps(cfg, indent=2)}\n```", ephemeral=True)

@tasks.loop(seconds=10)
async def ticker():
    global last
    if cfg["minutes"] <= 0 or time.time() - last < cfg["minutes"] * 60: return
    last = time.time()
    ch = client.get_channel(int(cfg["channel_id"]))
    if ch: await ch.send(cfg["message"])

@client.event
async def on_ready():
    await tree.sync()
    if not ticker.is_running(): ticker.start()
    print(f"login: {client.user}")

client.run(os.environ["BOT_TOKEN"])
