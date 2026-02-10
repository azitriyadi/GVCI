import socket
import pyautogui
import select
import os
import webbrowser 

# --- KONFIGURASI SERVER ---
IP_SERVER = "0.0.0.0" 
PORT = 65432
BUFFER_SIZE = 1024

# Setup Mouse
pyautogui.PAUSE = 0 
pyautogui.FAILSAFE = False 
screenWidth, screenHeight = pyautogui.size()

server_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server_socket.bind((IP_SERVER, PORT))
server_socket.setblocking(False)

print(f"=== GVCI SERVER: CHROME EDITION ===")
print(f"[INFO] Menunggu paket GST: (Gesture) atau CMD: (Command)...")

try:
    while True:
        ready = select.select([server_socket], [], [], 0.01)
        
        if ready[0]:
            # Kuras Buffer (Anti-Lag)
            data = None
            while True:
                try:
                    packet = server_socket.recv(BUFFER_SIZE)
                    data = packet
                except BlockingIOError:
                    break
            
            if data:
                pesan = data.decode('utf-8').lower()
                
                # --- 1. PROSES GESTURE ---
                if pesan.startswith("gst:"):
                    try:
                        koordinat = pesan.split(":")[1]
                        x_str, y_str = koordinat.split(",")
                        x, y = int(x_str), int(y_str)
                        safe_x = max(1, min(screenWidth - 2, x))
                        safe_y = max(1, min(screenHeight - 2, y))
                        pyautogui.moveTo(safe_x, safe_y)
                    except:
                        pass

                # --- 2. PROSES KLIK ---
                elif pesan.startswith("clk:"):
                    pyautogui.click()

                # --- 3. PROSES VOICE COMMAND ---
                elif pesan.startswith("cmd:"):
                    perintah = pesan.split(":")[1].strip()
                    print(f"[SUARA] Perintah masuk: '{perintah}'")
                    
                    # --- BUKA APLIKASI ---
                    if "buka google" in perintah or "buka browser" in perintah:
                        print(">> Membuka Google Chrome...")
                        # MEMAKSA CHROME (Bukan Edge)
                        os.system("start chrome https://google.com")
                    
                    elif "buka notepad" in perintah or "buka catatan" in perintah:
                        print(">> Membuka Notepad...")
                        os.system("start notepad")

                    # --- TUTUP APLIKASI (Force Kill) ---
                    elif "tutup google" in perintah or "tutup browser" in perintah:
                        print(">> Membunuh Proses Chrome...")
                        os.system("taskkill /f /im chrome.exe")
                    
                    elif "tutup notepad" in perintah or "tutup catatan" in perintah:
                        print(">> Membunuh Proses Notepad...")
                        os.system("taskkill /f /im notepad.exe")

                    # --- TUTUP UMUM (Alt+F4) ---
                    elif "tutup" in perintah or "keluar" in perintah:
                        print(">> Menekan Alt + F4...")
                        pyautogui.hotkey('alt', 'f4')
                    
                    else:
                        print(">> Perintah tidak dikenali.")

except KeyboardInterrupt:
    print("\n[STOP] Server berhenti.")
finally:
    server_socket.close()