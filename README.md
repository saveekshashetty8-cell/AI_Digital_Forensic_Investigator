# AI Digital Forensic Investigator



## Features Implemented
1. **Multi-Input Forensic Analysis:** Analyze suspicious SMS/text messages, paste URLs, or upload screenshots (OCR via Tesseract/Pillow).
2. **Hybrid AI/ML + Rule-Based Risk Scoring:** Combines a trained **TF-IDF + Logistic Regression** model (`train_model.py` -> `model.joblib`) with forensic rule-based checks to classify messages as **Low Risk**, **Medium Risk**, **High Risk**, or **Critical Risk** (0–100 score).
3. **6-Language Explanations:** **English**, **Kannada (ಕನ್ನಡ)**, **Tamil (தமிழ்)**, **Telugu (తెలుగు)**, **Hindi (हिन्दी)**, and **Tulu (ತುಳು)**.
4. **Read Aloud (Text-to-Speech):** Uses **gTTS** (MP3 audio) with automatic browser `speechSynthesis` fallback. *(Tulu uses Kannada voice fallback since gTTS does not yet provide a native Tulu voice.)*
5. **PDF Safety Report:** Download a formatted forensic report generated with **ReportLab**.
6. **Login, Forgot Password & 6-Digit OTP:** Secure registration/login with password hashing, Forgot Password flow, and 6-digit verification code (email SMTP mode or local demo mode).
7. **Permission-Based Guardian Portal & Gmail Alerts:** Users link a trusted guardian's email and explicitly grant/revoke permission per message. When `.env` is configured with a Gmail App Password, granting permission sends an email containing the message and report link.

## Quick Setup (Windows / VS Code)
1. Extract this ZIP and open the `AI_Digital_Forensic_Investigator` folder in VS Code.
2. Copy `.env.example` to `.env` and enter your Gmail address and 16-letter App Password under `SMTP_USER` and `SMTP_PASS`.
3. Install packages:
   ```powershell
   pip install -r requirements.txt
   ```
4. Train the ML model (optional — creates `model.joblib`):
   ```powershell
   python train_model.py
   ```
   *(To train on your own CSV dataset, place a CSV with `label,message` columns at `data/sms_dataset.csv` and re-run `python train_model.py`.)*
5. Run the app:
   ```powershell
   python app.py
   ```
6. Open Microsoft Edge and visit: `http://127.0.0.1:5000`
