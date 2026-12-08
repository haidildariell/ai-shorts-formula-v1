import os

HOOK = (
    "H:06:00 alarm,bal moved;'My AI farmed testnet overnight',"
    "loop '05:00 it broke'. "
)
CAPTION = "C:wbw,Inter Bold,center,$/time yellow(eye). "
RETENTION = (
    "R:0-2 hook,2-8s 02:00/03:30/05:00 1 line ea,8-20s failure,"
    "20-28s bal now,28-30s 'Tmrw:sell?' loop-back. "
)
TOOLS = "T:GPT script,EL v3,CC autocap,cut 2s,BGM-18dB."

TEXT = HOOK + CAPTION + RETENTION + TOOLS

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(TEXT)
