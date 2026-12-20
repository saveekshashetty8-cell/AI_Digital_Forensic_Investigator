"""Train a TF-IDF + Logistic Regression scam detector for AI Digital Forensic Investigator.

Usage:
    python train_model.py

If data/sms_dataset.csv exists (columns: label, message where label is spam/scam/1 or ham/safe/0),
it will train on that dataset. Otherwise, it trains on the built-in starter dataset and saves
the pipeline to model.joblib.
"""
import os
import csv
import joblib
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.metrics import classification_report, accuracy_score

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(BASE_DIR, "data", "sms_dataset.csv")
MODEL_PATH = os.path.join(BASE_DIR, "model.joblib")

STARTER_DATA = [
    ("spam", "URGENT! Your SBI bank account will be blocked today. Share your OTP 4829 immediately."),
    ("spam", "Congratulations! You have won Rs 50,000 cash prize in lucky draw. Click http://bit.ly/claim-now"),
    ("spam", "Final Notice: Your electricity bill is unpaid. Power will be cut tonight. Update KYC now."),
    ("spam", "Work from home and earn Rs 5000 daily! No experience needed. Click http://easyjob.xyz/apply"),
    ("spam", "Your PAN card is suspended. Verify Aadhaar and bank details at http://sbi-kyc-verify.xyz/login"),
    ("spam", "Instant loan pre-approved up to Rs 2,00,000 with no credit check. Share UPI PIN to proceed."),
    ("spam", "Dear customer, your HDFC credit card CVV verification is pending. Act now to avoid freeze."),
    ("spam", "Alert: Unauthorized login detected on PhonePe. Share verification code 7742 to cancel."),
    ("spam", "Free gift voucher worth Rs 10,000 waiting! Claim reward points at http://tinyurl.com/free-gift"),
    ("spam", "Police legal action notice! Pay pending fine immediately or face arrest. Contact now."),
    ("spam", "Guaranteed double investment return in 7 days. Send Rs 1000 via UPI link now."),
    ("spam", "Paytm KYC expired today! Click http://paytm-kyc-update.top/secure and enter OTP."),
    ("spam", "Last warning: Your SIM card will be deactivated within 2 hours. Call customer care now."),
    ("spam", "You are selected for part-time job earning 3000 per day. Message on link to start."),
    ("spam", "URGENT refund failed for your order. Enter debit card PIN at http://refund-bank.click"),
    ("ham", "Hey, are we meeting at the college library at 4 PM today?"),
    ("ham", "Mom asked to pick up milk and vegetables on your way home."),
    ("ham", "Your assignment submission deadline has been extended to Friday evening."),
    ("ham", "Happy birthday! Wishing you a great year ahead."),
    ("ham", "I reached home safely. Call me whenever you are free."),
    ("ham", "The project review presentation is scheduled for Monday morning at 10 AM."),
    ("ham", "Thanks for sending the notes! I will check them tonight."),
    ("ham", "Can you share the PDF slides from today's Software Engineering lecture?"),
    ("ham", "Your package has been delivered to the front desk. Have a nice day."),
    ("ham", "Let's grab lunch at the canteen after the third period."),
    ("ham", "Doctor appointment confirmed for tomorrow at 5:30 PM."),
    ("ham", "Please bring your lab record tomorrow for signature."),
    ("ham", "I am running 10 minutes late because of traffic."),
    ("ham", "Good morning! Hope you have a productive day."),
    ("ham", "Flight check-in is open for your booking tomorrow morning."),
]


def load_dataset():
    if os.path.exists(DATA_PATH):
        texts, labels = [], []
        with open(DATA_PATH, "r", encoding="utf-8", errors="ignore") as f:
            reader = csv.DictReader(f)
            for row in reader:
                msg = (row.get("message") or row.get("text") or "").strip()
                raw_label = (row.get("label") or row.get("class") or "").strip().lower()
                if not msg:
                    continue
                if raw_label in {"spam", "scam", "smishing", "phishing", "1", "true"}:
                    texts.append(msg)
                    labels.append(1)
                elif raw_label in {"ham", "safe", "legit", "0", "false"}:
                    texts.append(msg)
                    labels.append(0)
        if len(texts) >= 10:
            print(f"Loaded {len(texts)} rows from {DATA_PATH}")
            return texts, labels
    print(f"No custom CSV found at {DATA_PATH}. Using built-in starter dataset ({len(STARTER_DATA)} rows).")
    texts = [t for _, t in STARTER_DATA]
    labels = [1 if lbl == "spam" else 0 for lbl, _ in STARTER_DATA]
    return texts, labels


def main():
    texts, labels = load_dataset()
    X_train, X_test, y_train, y_test = train_test_split(
        texts, labels, test_size=0.25, random_state=42, stratify=labels
    )

    pipeline = Pipeline([
        ("tfidf", TfidfVectorizer(ngram_range=(1, 2), lowercase=True, stop_words="english")),
        ("clf", LogisticRegression(max_iter=1000, class_weight="balanced")),
    ])

    pipeline.fit(X_train, y_train)
    preds = pipeline.predict(X_test)
    acc = accuracy_score(y_test, preds)
    print(f"\nValidation Accuracy: {acc * 100:.2f}%")
    print("\nClassification Report:")
    print(classification_report(y_test, preds, target_names=["Safe (Ham)", "Scam (Spam)"]))

    # Refit on full dataset before saving for app use
    pipeline.fit(texts, labels)
    joblib.dump(pipeline, MODEL_PATH)
    print(f"Saved trained model to: {MODEL_PATH}")


if __name__ == "__main__":
    main()
