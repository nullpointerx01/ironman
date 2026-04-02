import socket
import os
import platform
import time
import webbrowser

# ==========================================
# ------------ CONFIGURATION ---------------
# ==========================================
# Set this to "AIR", "PRO", or "STRIX"
DEVICE_ROLE = "AIR"

# Core Settings
PORT = 42069
YT_URL = "https://www.youtube.com/watch?v=IyR25B-IGyg&t=5s"
# ==========================================
import threading

def trigger_air_interfaces():
    print("Initiating Main MacBook AIR sequence...")
    
    # Launch Chrome in app mode immediately
    os.system('open -n -a "Google Chrome" --args --app="https://cybermap.kaspersky.com/"')
    
    # Force fullscreen in background after Chrome has a moment to open
    def go_fullscreen():
        # Retry every 100ms until Chrome window is ready and fullscreen succeeds
        for _ in range(20):
            time.sleep(0.1)
            result = os.system(
                'osascript -e \'tell application "Google Chrome" to activate\' '
                '-e \'tell application "System Events" to tell process "Google Chrome" to set value of attribute "AXFullScreen" of window 1 to true\' '
                '2>/dev/null'
            )
            if result == 0:
                break
    threading.Thread(target=go_fullscreen, daemon=True).start()

def trigger_pro_interfaces():
    print("Initiating Mac PRO sequence...")
    
    # Search for and play 'Mist' on Apple Music, then go full screen
    apple_music_script = '''
    tell application "Music"
        activate
        search browser playlist 1 for "Mist"
        delay 1
        play
    end tell
    tell application "System Events"
        tell process "Music"
            delay 0.5
            set value of attribute "AXFullScreen" of window 1 to true
        end tell
    end tell
    '''
    os.system(f"osascript -e '{apple_music_script}'")


def trigger_strix_interfaces():
    print("Initiating Windows STRIX sequence...")
    
    # Open VS Code
    os.system('start code')

def start_client():
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    if hasattr(socket, "SO_REUSEPORT"):
        sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEPORT, 1)
        
    sock.bind(('', PORT))
    print(f"🛡️ JARVIS Seamless Client Started on {platform.system()} as ROLE: {DEVICE_ROLE}")
    print(f"Waiting for signal on port {PORT}...")
    
    while True:
        try:
            data, addr = sock.recvfrom(1024)
            message = data.decode('utf-8')
            
            if message == "JARVIS_WAKE_UP":
                print(f"🔔 Received wake signal from {addr[0]}! Deploying {DEVICE_ROLE} interfaces natively...")
                if DEVICE_ROLE == "AIR":
                    trigger_air_interfaces()
                elif DEVICE_ROLE == "PRO":
                    trigger_pro_interfaces()
                elif DEVICE_ROLE == "STRIX":
                    trigger_strix_interfaces()
                else:
                    print(f"Unknown DEVICE_ROLE ({DEVICE_ROLE}). Playing fallback interface.")
                    webbrowser.open("https://geektyper.com/avengers/", new=1)
                    
        except Exception as e:
            print(f"Error receiving data: {e}")

if __name__ == "__main__":
    try:
        start_client()
    except KeyboardInterrupt:
        print("\nJARVIS offline.")
