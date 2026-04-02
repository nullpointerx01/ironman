# 🦾 Iron Man JARVIS Clap Trigger

Clap your hands → every device in your room transforms into a futuristic Iron Man interface simultaneously.

## How It Works

1. **`clap_listener.py`** runs on one device (with a mic). It listens for a loud clap and broadcasts a `JARVIS_WAKE_UP` signal over your local Wi-Fi via UDP.
2. **`iron_man_client.py`** runs on all your devices. It waits for the signal and deploys a unique Iron Man-style interface tailored to each machine.

## Device Roles

| Device | What Opens |
|---|---|
| `AIR` | Kaspersky 3D Cyber Threat Globe (fullscreen) |
| `PRO` | Apple Music → "Mist" (fullscreen) |
| `STRIX` | VS Code |

## Setup

### Listener Device (the one you clap near)
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python clap_listener.py
```

### All Other Devices
1. Open `iron_man_client.py` and set `DEVICE_ROLE` at the top to `"AIR"`, `"PRO"`, or `"STRIX"`.
2. Run:
```bash
python iron_man_client.py
```
> No extra dependencies needed on client devices — uses only Python built-ins.

## Requirements
- All devices must be on the **same Wi-Fi network**
- **Google Chrome** installed on Mac devices
- Python 3.x on all devices

## Exit
- **Mac:** `Cmd + Q` to quit Chrome fullscreen
- **Windows:** `Alt + F4`

---
*"JARVIS, deploy the suit."*
