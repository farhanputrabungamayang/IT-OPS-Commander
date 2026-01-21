# 🛡️ IT-OPS Commander: Remote Administration Bot

**IT-OPS Commander** is a sophisticated Python-based automation tool designed for System Administrators and IT Support professionals. It allows for secure, remote monitoring and control of workstations directly via a Telegram interface.

Built with **Cybersecurity** and **Remote Management** principles in mind.

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?style=for-the-badge&logo=python)
![Telegram](https://img.shields.io/badge/API-Telegram_Bot-blue?style=for-the-badge&logo=telegram)
![OpenCV](https://img.shields.io/badge/Vision-OpenCV-green?style=for-the-badge&logo=opencv)
![Platform](https://img.shields.io/badge/Platform-Windows-0078D6?style=for-the-badge&logo=windows)

## 📸 Key Capabilities

### 1. 🚨 Intruder Alert System (Hacker Style GUI)
Send urgent, full-screen popup alerts to the workstation user. Perfect for notifying users about security breaches or maintenance.
<img width="1280" height="720" alt="image" src="https://github.com/user-attachments/assets/54678db5-40e8-4f27-98f2-7358aa33da4d" />


### 2. 👁️ Remote Surveillance
* **/cam**: Silently captures webcam snapshots to verify physical security.
* **/screen**: Real-time desktop screenshot to monitor user activity.
<img width="1599" height="899" alt="image" src="https://github.com/user-attachments/assets/5e9bd192-9677-4ac1-8dc4-f27fc8a5776a" />


### 3. ⚡ Power & Browser Control (V3.0)
* **/restart**: Initiates a remote system restart with a 5-second countdown.
* **/shutdown**: Remote power-off sequence (Emergency Killswitch).
* **/open [url]**: Remotely opens a specific website or video on the target machine.

### 4. 🔒 System Telemetry & Security
* **/lock**: Remotely locks the Windows workstation using `ctypes` API to prevent unauthorized access.
* **/status**: Live telemetry of CPU, RAM, and Disk usage.
<img width="1163" height="416" alt="image" src="https://github.com/user-attachments/assets/f01b9b61-a0d5-4eca-a2da-f3457fca5ee9" />

## 🛠️ Tech Stack

* **Core Engine:** Python 3.10+
* **Communication:** Telegram Bot API (`pyTelegramBotAPI`)
* **System Interface:** `psutil` (Telemetry), `ctypes` (Windows API), `subprocess`
* **Computer Vision:** OpenCV (`cv2`)
* **Automation:** `pyautogui`, `webbrowser`

## 🚀 Installation

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/farhanputrabungamayang/IT-OPS-Commander.git](https://github.com/farhanputrabungamayang/IT-OPS-Commander.git)
   cd IT-OPS-Commander
