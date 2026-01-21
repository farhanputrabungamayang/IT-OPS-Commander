# 🛡️ IT-OPS Commander: Remote Administration Bot

**IT-OPS Commander** is a sophisticated Python-based automation tool designed for System Administrators and IT Support professionals. It allows for secure, remote monitoring and control of workstations directly via a Telegram interface.

Built with **Cybersecurity** and **Remote Management** principles in mind.

![Python](https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python)
![Telegram](https://img.shields.io/badge/API-Telegram_Bot-blue?style=for-the-badge&logo=telegram)
![OpenCV](https://img.shields.io/badge/Vision-OpenCV-green?style=for-the-badge&logo=opencv)

## 📸 Key Capabilities

### 1. 🚨 Intruder Alert System (Hacker Style GUI)
Send urgent, full-screen popup alerts to the workstation user. Perfect for notifying users about security breaches or maintenance.
*(Taruh Foto Screenshot Layar Hitam Hijau Disini)*

### 2. 👁️ Remote Surveillance
* **/cam**: Silently captures webcam snapshots to verify physical security.
* **/screen**: Real-time desktop screenshot to monitor user activity.

### 3. 🔒 Security & Control
* **/lock**: Remotely locks the Windows workstation using `ctypes` API (Emergency Killswitch).
* **/status**: Live telemetry of CPU, RAM, and Disk usage.

## 🛠️ Tech Stack

* **Core Engine:** Python 3.10+
* **Communication:** Telegram Bot API (`pyTelegramBotAPI`)
* **System Interface:** `psutil` (Telemetry), `ctypes` (Windows API), `subprocess`
* **Computer Vision:** OpenCV (`cv2`)
* **Automation:** `pyautogui`

## 🚀 Installation

1. Clone the repository:
   ```bash
   git clone [https://github.com/USERNAME_MASBRO/IT-OPS-Commander.git](https://github.com/USERNAME_MASBRO/IT-OPS-Commander.git)