import cv2
import numpy as np
import HandTrack as ht
import socket
import threading
import speech_recognition as sr
import customtkinter as ctk  # Library UI Modern
from PIL import Image, ImageTk # Untuk memproses gambar ke GUI

# --- KONFIGURASI ---
IP_TARGET = "127.0.0.1"
PORT_TARGET = 65432
W_SCREEN_SERVER = 1920 
H_SCREEN_SERVER = 1080
FRAME_MARGIN = 100       
SMOOTHING = 5            
CLICK_DISTANCE = 25 

# Setup Socket
client_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

# --- CLASS UTAMA APLIKASI GUI ---
class GVCIApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # 1. Konfigurasi Jendela Aplikasi
        self.title("GVCI Controller - Network Programming")
        self.geometry("1100x700")
        ctk.set_appearance_mode("Dark")  # Mode Gelap
        ctk.set_default_color_theme("blue")

        # Variabel Logika
        self.cap = cv2.VideoCapture(0)
        self.detector = ht.handDetector(maxHands=1)
        self.plocX, self.plocY = 0, 0
        self.is_running = True
        self.status_suara = "Mic Standby..."

        # 2. Membuat Layout (Grid)
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # --- PANEL KIRI (SIDEBAR) ---
        self.sidebar_frame = ctk.CTkFrame(self, width=200, corner_radius=0)
        self.sidebar_frame.grid(row=0, column=0, rowspan=4, sticky="nsew")
        self.sidebar_frame.grid_rowconfigure(4, weight=1)

        self.logo_label = ctk.CTkLabel(self.sidebar_frame, text="GVCI\nSYSTEM", font=ctk.CTkFont(size=25, weight="bold"))
        self.logo_label.grid(row=0, column=0, padx=20, pady=(20, 10))
        
        self.lbl_server = ctk.CTkLabel(self.sidebar_frame, text=f"Target IP:\n{IP_TARGET}", text_color="gray")
        self.lbl_server.grid(row=1, column=0, padx=20, pady=10)

        self.separator = ctk.CTkLabel(self.sidebar_frame, text="-----------------", text_color="gray")
        self.separator.grid(row=2, column=0)

        # Indikator Mode (Gesture/Click)
        self.mode_label = ctk.CTkButton(self.sidebar_frame, text="MODE: IDLE", fg_color="#333333", state="disabled")
        self.mode_label.grid(row=3, column=0, padx=20, pady=10)

        # Instruksi
        instructions = "Instruksi:\n1. Telunjuk = Gerak\n2. Telunjuk+Tengah = Klik\n3. Suara 'Buka Google'\n4. Suara 'Tutup'"
        self.instr_label = ctk.CTkLabel(self.sidebar_frame, text=instructions, justify="left", font=ctk.CTkFont(size=12))
        self.instr_label.grid(row=5, column=0, padx=20, pady=20, sticky="w")

        # Tombol Keluar
        self.btn_exit = ctk.CTkButton(self.sidebar_frame, text="KELUAR / STOP", fg_color="#FF4444", hover_color="#CC0000", command=self.on_close)
        self.btn_exit.grid(row=6, column=0, padx=20, pady=20)

        # --- PANEL UTAMA (KAMERA) ---
        self.video_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.video_frame.grid(row=0, column=1, padx=20, pady=(20, 0), sticky="nsew")
        
        self.video_label = ctk.CTkLabel(self.video_frame, text="") # Tempat Gambar Kamera
        self.video_label.pack(expand=True, fill="both")

        # --- PANEL BAWAH (LOG SUARA) ---
        self.log_frame = ctk.CTkFrame(self, height=150)
        self.log_frame.grid(row=1, column=1, padx=20, pady=20, sticky="ew")
        
        self.lbl_voice_status = ctk.CTkLabel(self.log_frame, text="VOICE LOG:", font=ctk.CTkFont(weight="bold"))
        self.lbl_voice_status.pack(anchor="w", padx=10, pady=(10,0))
        
        self.txt_log = ctk.CTkTextbox(self.log_frame, height=80, text_color="#00FF00", font=ctk.CTkFont(family="Consolas"))
        self.txt_log.pack(fill="both", padx=10, pady=10)
        self.txt_log.insert("0.0", ">> System Ready...\n>> Menunggu Perintah Suara...\n")

        # 3. Jalankan Thread Suara
        self.thread_voice = threading.Thread(target=self.voice_listener)
        self.thread_voice.daemon = True
        self.thread_voice.start()

        # 4. Mulai Loop Video
        self.update_camera()

    # --- FUNGSI VIDEO LOOP ---
    def update_camera(self):
        if not self.is_running: return

        success, img = self.cap.read()
        if success:
            img = self.detector.findHands(img)
            lmList, bbox = self.detector.findPosition(img)
            
            # Gambar Kotak Area Gerak
            cv2.rectangle(img, (FRAME_MARGIN, FRAME_MARGIN), 
                          (640 - FRAME_MARGIN, 480 - FRAME_MARGIN), (255, 0, 255), 2)
            
            # --- LOGIKA GESTURE ---
            if len(lmList) != 0:
                fingers = self.detector.fingersUp()
                x1, y1 = lmList[8][1:]
                
                # Mode Gerak
                if fingers[1] == 1 and fingers[2] == 0:
                    self.mode_label.configure(text="MODE: GERAK", fg_color="#00AA00") # Update UI Sidebar
                    
                    x3 = np.interp(x1, (FRAME_MARGIN, 640 - FRAME_MARGIN), (0, W_SCREEN_SERVER))
                    y3 = np.interp(y1, (FRAME_MARGIN, 480 - FRAME_MARGIN), (0, H_SCREEN_SERVER))
                    
                    clocX = self.plocX + (x3 - self.plocX) / SMOOTHING
                    clocY = self.plocY + (y3 - self.plocY) / SMOOTHING
                    
                    target_x, target_y = int(clocX), int(clocY)
                    client_socket.sendto(f"GST:{target_x},{target_y}".encode('utf-8'), (IP_TARGET, PORT_TARGET))
                    
                    cv2.circle(img, (x1, y1), 15, (0, 255, 0), cv2.FILLED)
                    self.plocX, self.plocY = clocX, clocY

                # Mode Klik
                elif fingers[1] == 1 and fingers[2] == 1:
                    length, img, _ = self.detector.findDistance(8, 12, img)
                    
                    if length < CLICK_DISTANCE:
                        self.mode_label.configure(text=">> KLIK! <<", fg_color="#CC0000") # Update UI Sidebar
                        client_socket.sendto(b"CLK:LEFT", (IP_TARGET, PORT_TARGET))
                    else:
                        self.mode_label.configure(text="SIAP KLIK", fg_color="#FFA500")

            else:
                self.mode_label.configure(text="MENCARI TANGAN", fg_color="#333333")

            # --- KONVERSI GAMBAR KE GUI ---
            # OpenCV pakai BGR, GUI pakai RGB. Harus dibalik.
            img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
            img = cv2.flip(img, 1) # Efek Cermin
            
            # Jadikan Image Object
            img_pil = Image.fromarray(img)
            img_tk = ctk.CTkImage(light_image=img_pil, dark_image=img_pil, size=(640, 480))
            
            self.video_label.configure(image=img_tk)
            self.video_label.image = img_tk
        
        # Panggil fungsi ini lagi setelah 10ms (Biar jadi loop)
        self.after(10, self.update_camera)

    # --- FUNGSI SUARA (Sama seperti sebelumnya, tapi update GUI) ---
    def voice_listener(self):
        recognizer = sr.Recognizer()
        mic = sr.Microphone()
        
        with mic as source:
            self.log_message("[MIC] Mengkalibrasi kebisingan...")
            recognizer.adjust_for_ambient_noise(source)
        
        self.log_message("[MIC] Siap mendengarkan!")
        
        while self.is_running:
            try:
                with mic as source:
                    audio = recognizer.listen(source, timeout=5, phrase_time_limit=5)
                    teks = recognizer.recognize_google(audio, language='id-ID')
                    
                    self.log_message(f"[DETECTED] '{teks}'")
                    
                    # Kirim ke Server
                    pesan_cmd = f"CMD:{teks}"
                    client_socket.sendto(pesan_cmd.encode('utf-8'), (IP_TARGET, PORT_TARGET))
                    
            except sr.WaitTimeoutError:
                pass
            except sr.UnknownValueError:
                pass
            except Exception as e:
                self.log_message(f"[ERROR] {e}")

    # Fungsi Helper buat Nulis Log ke Layar Bawah
    def log_message(self, msg):
        self.txt_log.insert("end", f">> {msg}\n")
        self.txt_log.see("end") # Auto scroll ke bawah

    def on_close(self):
        self.is_running = False
        self.cap.release()
        client_socket.close()
        self.destroy()

# --- JALANKAN APLIKASI ---
if __name__ == "__main__":
    app = GVCIApp()
    app.mainloop()