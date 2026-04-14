# 🔐 Secure Input Monitoring System

A real-time input monitoring system with encrypted logging and interactive dashboard built using Python and Streamlit.

## 🚀 Features

- Real-time keystroke monitoring
- AES-based encryption (Fernet)
- Live dashboard (Streamlit)
- Filtering (apps, keys, logs)
- Automatic log trimming
- Manual decryption tool

## 🛠️ Tech Stack

- Python
- Streamlit
- Cryptography (Fernet)
- Pandas
- Pynput

## ⚙️ Setup

1. Clone repo:
 cd secure-input-monitor
3. Install dependencies:
pip install -r requirements.txt
4. Generate key:
python -c "from cryptography.fernet import Fernet; print(Fernet.generate_key().decode())"
4. Create `key.txt` and paste key inside
5. Run app:
python -m streamlit run dashboard.py

## ⚠️ Disclaimer

This project is for educational and ethical cybersecurity purposes only. Do not use without consent.

## 📈 Future Improvements

- Typing behavior analysis
- Threat detection system
- Export logs feature
