import sounddevice as sd
import numpy as np
import socket
import time

# ----- CONFIGURATION -----
THRESHOLD = 10     # Volume threshold (0-100+). Adjust if too sensitive or not sensitive enough.
PORT = 42069            # UDP Port for broadcast
COOLDOWN = 3            # Seconds to wait between claps so it doesn't trigger 10 times per clap
# -------------------------

last_clap_time = 0

def create_udp_socket():
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.setsockopt(socket.SOL_SOCKET, socket.SO_BROADCAST, 1)
    return sock

def broadcast_clap(sock):
    print("\n👏 CLAP DETECTED! Broadcasting 'JARVIS, WAKE UP!' over the network...")
    message = b"JARVIS_WAKE_UP"
    try:
        # 255.255.255.255 broadcasts to all devices on the local network (Wi-Fi)
        sock.sendto(message, ('255.255.255.255', PORT))
    except Exception as e:
        print(f"Error broadcasting: {e}")

def audio_callback(indata, frames, time_info, status):
    global last_clap_time
    if status:
        pass # Ignore minor status warnings like 'input overflow'
    
    # Calculate the root mean square (volume) of the audio chunk
    volume_norm = np.linalg.norm(indata) * 10
    
    current_time = time.time()
    
    # If the volume spikes past our threshold, and our cooldown has passed, trigger it!
    if volume_norm > THRESHOLD and (current_time - last_clap_time) > COOLDOWN:
        last_clap_time = current_time
        broadcast_clap(udp_sock)

if __name__ == "__main__":
    print(f"🎤 JARVIS Clap Listener Offline.")
    print("Initializing...")
    time.sleep(1)
    print(f"🎤 JARVIS Clap Listener Started. Listening on default microphone...")
    print(f"Current threshold: {THRESHOLD} (Adjust in code if it triggers too easily or doesn't trigger)")
    
    udp_sock = create_udp_socket()
    
    try:
        # Open audio stream. sounddevice automatically picks the system's default mic.
        with sd.InputStream(callback=audio_callback):
            while True:
                sd.sleep(1000)
    except KeyboardInterrupt:
        print("\nStopping listener. System offline.")
    except Exception as e:
        print(f"\nError: {e}\n\nDid you forget to install the dependencies?\nRun: pip install -r requirements.txt")
