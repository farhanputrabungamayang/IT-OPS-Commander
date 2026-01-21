import telebot
import psutil
import pyautogui
import cv2
import os
import time
import platform
import ctypes 
import subprocess 
import sys
import webbrowser # <--- Tambahan buat fitur buka browser

# --- KONFIGURASI ---
# ⚠️ JANGAN LUPA: Pas nanti upload ke GitHub, Token ini DIGANTI jadi 'YOUR_TOKEN_HERE'
TOKEN = 'MASUKKAN_TOKEN_TELEGRAM_ANDA_DISINI'
bot = telebot.TeleBot(TOKEN)

print("🤖 IT-OPS COMMANDER V3.0 ONLINE...")
print("✅ Menunggu Perintah...")

# 1. Perintah /start
@bot.message_handler(commands=['start', 'help'])
def send_welcome(message):
    help_text = """
    👮‍♂️ **IT-OPS COMMANDER V3.0** 👮‍♂️
    
    **POWER CONTROL:**
    /restart - Restart Laptop (Countdown 5s)
    /shutdown - Matikan Laptop (Countdown 5s)
    /lock    - Kunci Layar
    
    **SURVEILLANCE:**
    /cam     - Intip Webcam (CCTV)
    /screen  - Intip Layar (Screenshot)
    /status  - Cek CPU/RAM
    
    **PRANK & UTILITY:**
    /msg [isi] - Kirim Pesan Hacker
    /open [url] - Buka Link Website (Youtube dll)
    """
    bot.reply_to(message, help_text, parse_mode="Markdown")

# 2. Perintah /restart (DENGAN COUNTDOWN)
@bot.message_handler(commands=['restart'])
def restart_pc(message):
    try:
        # Kirim pesan awal
        sent_msg = bot.reply_to(message, "⚠️ **INITIATING RESTART SEQUENCE...**")
        
        # Countdown 5 Detik (Edit pesan biar keren)
        for i in range(5, 0, -1):
            bot.edit_message_text(f"⚠️ **INITIATING RESTART SEQUENCE...**\n⏳ T-Minus {i} seconds...", 
                                  chat_id=sent_msg.chat.id, message_id=sent_msg.message_id, parse_mode="Markdown")
            time.sleep(1)
            
        bot.edit_message_text("👋 **REBOOTING SYSTEM NOW!**\nSee you on the other side.", 
                              chat_id=sent_msg.chat.id, message_id=sent_msg.message_id, parse_mode="Markdown")
        
        # Eksekusi Restart Windows
        os.system("shutdown /r /t 0")
        
    except Exception as e:
        bot.reply_to(message, f"❌ Gagal Restart: {e}")

# 3. Perintah /shutdown (DENGAN COUNTDOWN)
@bot.message_handler(commands=['shutdown'])
def shutdown_pc(message):
    try:
        sent_msg = bot.reply_to(message, "⛔ **INITIATING SHUTDOWN SEQUENCE...**")
        
        for i in range(5, 0, -1):
            bot.edit_message_text(f"⛔ **INITIATING SHUTDOWN SEQUENCE...**\n🌑 System goes dark in {i}s...", 
                                  chat_id=sent_msg.chat.id, message_id=sent_msg.message_id, parse_mode="Markdown")
            time.sleep(1)
            
        bot.edit_message_text("🔌 **POWERING OFF.** Goodnight.", 
                              chat_id=sent_msg.chat.id, message_id=sent_msg.message_id, parse_mode="Markdown")
        
        # Eksekusi Shutdown Windows
        os.system("shutdown /s /t 0")
        
    except Exception as e:
        bot.reply_to(message, f"❌ Gagal Shutdown: {e}")

# 4. Perintah /open (BUKA BROWSER)
@bot.message_handler(commands=['open'])
def open_url(message):
    try:
        url = message.text.replace("/open", "").strip()
        if not url:
            bot.reply_to(message, "⚠️ Masukkan linknya! Contoh:\n`/open https://www.youtube.com/watch?v=dQw4w9WgXcQ`")
            return
            
        bot.reply_to(message, f"🌐 Membuka browser: {url}...")
        webbrowser.open(url)
        
    except Exception as e:
        bot.reply_to(message, f"❌ Gagal buka link: {e}")

# --- FITUR LAMA YANG TETAP DIPERTAHANKAN ---

@bot.message_handler(commands=['status'])
def check_status(message):
    try:
        cpu = psutil.cpu_percent(interval=1)
        ram = psutil.virtual_memory().percent
        bot.reply_to(message, f"📊 STATUS: CPU {cpu}% | RAM {ram}%")
    except: pass

@bot.message_handler(commands=['screen'])
def send_screenshot(message):
    try:
        bot.send_chat_action(message.chat.id, 'upload_photo')
        pyautogui.screenshot("screen_temp.png")
        with open("screen_temp.png", "rb") as photo:
            bot.send_photo(message.chat.id, photo)
    except: pass

@bot.message_handler(commands=['cam'])
def snap_webcam(message):
    try:
        bot.send_chat_action(message.chat.id, 'upload_photo')
        cap = cv2.VideoCapture(0)
        ret, frame = cap.read()
        if ret:
            cv2.imwrite("webcam_temp.jpg", frame)
            cap.release()
            with open("webcam_temp.jpg", "rb") as photo:
                bot.send_photo(message.chat.id, photo)
        else:
            bot.reply_to(message, "❌ Kamera Gagal")
            cap.release()
    except: pass

@bot.message_handler(commands=['lock'])
def lock_screen(message):
    bot.reply_to(message, "🔒 Mengunci Layar...")
    ctypes.windll.user32.LockWorkStation()

# Perintah /msg (HACKER STYLE)
@bot.message_handler(commands=['msg'])
def send_custom_popup(message):
    try:
        msg_text = message.text.replace("/msg", "").strip()
        if not msg_text:
            bot.reply_to(message, "⚠️ Ketik pesannya! Contoh: `/msg Awas!`")
            return

        bot.reply_to(message, f"🚀 Mengirim pesan HACKER: '{msg_text}'...")

        popup_code = f"""
import tkinter as tk
import winsound

def close_popup():
    root.destroy()

root = tk.Tk()
root.title("ALERT")
root.configure(bg="#000000")
root.attributes('-fullscreen', True)
root.attributes('-topmost', True)

try:
    winsound.MessageBeep(winsound.MB_ICONHAND)
except: pass

tk.Label(root, text="⚠️ SYSTEM ALERT ⚠️", bg="#000000", fg="red", font=("Courier", 40, "bold")).pack(pady=50)
tk.Label(root, text="{msg_text}", bg="#000000", fg="#00FF00", font=("Courier", 30, "bold"), wraplength=1000).pack(expand=True)
tk.Button(root, text="[ ACKNOWLEDGE ]", command=close_popup, bg="#333", fg="white", font=("Courier", 20)).pack(pady=50)

root.mainloop()
"""
        with open("temp_alert.py", "w", encoding="utf-8") as f:
            f.write(popup_code)
        subprocess.Popen([sys.executable, "temp_alert.py"], shell=True)
        bot.reply_to(message, "✅ Popup Hacker Muncul!")

    except Exception as e:
        bot.reply_to(message, f"❌ Gagal: {e}")

# Loop
while True:
    try:
        bot.polling(non_stop=True)
    except:
        time.sleep(5)