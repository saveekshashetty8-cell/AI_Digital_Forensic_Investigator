# Human-readable multilingual explanations for:
# English (en), Kannada (kn), Tamil (ta), Telugu (te), Hindi (hi), and Tulu (tcy).

SUPPORTED_LANGS = ("en", "kn", "ta", "te", "hi", "tcy")

RISK_LABELS = {
    "en": {
        "Low Risk": "Low Risk",
        "Medium Risk": "Medium Risk",
        "High Risk": "High Risk",
        "Critical Risk": "Critical Risk",
    },
    "kn": {
        "Low Risk": "ಕಡಿಮೆ ಅಪಾಯ (Low Risk)",
        "Medium Risk": "ಮಧ್ಯಮ ಅಪಾಯ (Medium Risk)",
        "High Risk": "ಹೆಚ್ಚು ಅಪಾಯ (High Risk)",
        "Critical Risk": "ತೀವ್ರ ಅಪಾಯ (Critical Risk)",
    },
    "ta": {
        "Low Risk": "குறைந்த ஆபத்து (Low Risk)",
        "Medium Risk": "நடுத்தர ஆபத்து (Medium Risk)",
        "High Risk": "அதிக ஆபத்து (High Risk)",
        "Critical Risk": "மிகத் தீவிர ஆபத்து (Critical Risk)",
    },
    "te": {
        "Low Risk": "తక్కువ ప్రమాదం (Low Risk)",
        "Medium Risk": "మధ్యస్థ ప్రమాదం (Medium Risk)",
        "High Risk": "అధిక ప్రమాదం (High Risk)",
        "Critical Risk": "తీవ్రమైన ప్రమాదం (Critical Risk)",
    },
    "hi": {
        "Low Risk": "कम जोखिम (Low Risk)",
        "Medium Risk": "मध्यम जोखिम (Medium Risk)",
        "High Risk": "उच्च जोखिम (High Risk)",
        "Critical Risk": "अत्यधिक जोखिम (Critical Risk)",
    },
    "tcy": {
        "Low Risk": "ಕಮ್ಮಿ ಅಪಾಯೊ (Low Risk)",
        "Medium Risk": "ಮಧ್ಯಮ ಅಪಾಯೊ (Medium Risk)",
        "High Risk": "ಜಾಸ್ತಿ ಅಪಾಯೊ (High Risk)",
        "Critical Risk": "ಬಾರಿ ಅಪಾಯೊ (Critical Risk)",
    },
}

SIGNAL_EXPLANATIONS = {
    "otp_request": {
        "en": "It asks for an OTP, PIN, or secret verification code. Never share these with anyone.",
        "kn": "ಈ ಸಂದೇಶವು OTP, PIN ಅಥವಾ ರಹಸ್ಯ ಕೋಡ್ ಕೇಳುತ್ತಿದೆ. ಇವನ್ನು ಯಾರೊಂದಿಗೂ ಹಂಚಿಕೊಳ್ಳಬೇಡಿ.",
        "ta": "இந்த செய்தி OTP, PIN அல்லது ரகசிய குறியீட்டை கேட்கிறது. இதை யாருடனும் பகிர வேண்டாம்.",
        "te": "ఈ సందేశం OTP, PIN లేదా రహస్య కోడ్‌ను అడుగుతోంది. వీటిని ఎవరితోనూ పంచుకోకండి.",
        "hi": "यह संदेश OTP, PIN या गुप्त कोड मांग रहा है। इन्हें कभी किसी के साथ साझा न करें।",
        "tcy": "ಈ ಸಂದೇಶೊ OTP, PIN ಅತ್ತ್‌ಡ ಗುಟ್ಟುದ ಕೋಡ್ ಕೇನೊಂದು ಉಂಡು. ಉಂದೆನ್ ಏರೆಡಲಾ ಪಟ್ಟೊಣೊಡ್ಚಿ.",
    },
    "urgency_threat": {
        "en": "It creates panic or threatens to block your account to force quick action.",
        "kn": "ತ್ವರಿತವಾಗಿ ಪ್ರತಿಕ್ರಿಯಿಸುವಂತೆ ಮಾಡಲು ಭಯ ಹುಟ್ಟಿಸುತ್ತಿದೆ ಅಥವಾ ಖಾತೆ ಬ್ಲಾಕ್ ಮಾಡುವ ಬೆದರಿಕೆ ನೀಡುತ್ತಿದೆ.",
        "ta": "விரைவாக செயல்பட வைக்க அச்சத்தை உருவாக்குகிறது அல்லது கணக்கை முடக்குவதாக மிரட்டுகிறது.",
        "te": "వెంటనే స్పందించేలా భయం కలిగిస్తోంది లేదా ఖాతాను బ్లాక్ చేస్తామని బెదిరిస్తోంది.",
        "hi": "यह डर पैदा करके या खाता बंद करने की धमकी देकर आपसे तुरंत कदम उठवाने की कोशिश कर रहा है।",
        "tcy": "ಬೇಗೊ ಉತ್ತರ ಕೊರೊಡು ಪಂಡ್‌ದ್ ಪೋಡಿಗೆ ಹುಟ್ಟುಸೊಂದು ಉಂಡು ಅತ್ತ್‌ಡ ಖಾತೆ ಬ್ಲಾಕ್ ಆಪುಂಡು ಪಂಡ್‌ದ್ ಬೆದರಿಕೆ ಪಾಡುಂಡು.",
    },
    "banking_kyc": {
        "en": "It mentions bank details, KYC, PAN, Aadhaar, or unpaid bills to trick you.",
        "kn": "ನಿಮ್ಮನ್ನು ಮೋಸಗೊಳಿಸಲು ಬ್ಯಾಂಕ್ ವಿವರಗಳು, KYC, PAN, ಆಧಾರ್ ಅಥವಾ ಬಿಲ್ ಬಗ್ಗೆ ಪ್ರಸ್ತಾಪಿಸುತ್ತಿದೆ.",
        "ta": "உங்களை ஏமாற்ற வங்கி விவரங்கள், KYC, PAN, ஆதார் அல்லது பில் பற்றி குறிப்பிடுகிறது.",
        "te": "మిమ్మల్ని మోసం చేయడానికి బ్యాంక్ వివరాలు, KYC, PAN, ఆధార్ లేదా బిల్లుల గురించి ప్రస్తావిస్తోంది.",
        "hi": "यह आपको धोखा देने के लिए बैंक विवरण, KYC, PAN, आधार या बकाया बिल का ज़िक्र कर रहा है।",
        "tcy": "ಇರೆನ್ ಮೋಸ ಮಲ್ಪೆರೆ ಬ್ಯಾಂಕ್ ವಿವರೊ, KYC, PAN, ಆಧಾರ್ ಅತ್ತ್‌ಡ ಬಿಲ್‌ದ ಬಗ್ಗೆ ಪನೊಂದು ಉಂಡು.",
    },
    "prize_lottery": {
        "en": "It promises fake lottery winnings, cash prizes, or free rewards.",
        "kn": "ಸುಳ್ಳು ಲಾಟರಿ, ನಗದು ಬಹುಮಾನ ಅಥವಾ ಉಚಿತ ಉಡುಗೊರೆಯ ಆಸೆ ತೋರಿಸುತ್ತಿದೆ.",
        "ta": "போலி லாட்டரி, பணப் பரிசு அல்லது இலவச வெகுமதிகளை உறுதியளிக்கிறது.",
        "te": "నకిలీ లాటరీ, నగదు బహుమతులు లేదా ఉచిత రివార్డులను చూపిస్తోంది.",
        "hi": "यह नकली लॉटरी, नकद इनाम या मुफ्त उपहार का लालच दे रहा है।",
        "tcy": "ಉಂದು ಸುಳ್ಳು ಲಾಟರಿ, ದುಡ್ಡುದ ಬಹುಮಾನೊ ಅತ್ತ್‌ಡ ಉಚಿತ ಉಡುಗೊರೆದ ಆಸೆ ತೋಜಾವೊಂದು ಉಂಡು.",
    },
    "job_loan_scam": {
        "en": "It promotes unrealistic daily earnings, instant loans, or guaranteed returns.",
        "kn": "ಅಸಾಧ್ಯವಾದ ದಿನದ ಆದಾಯ, ತಕ್ಷಣದ ಸಾಲ ಅಥವಾ ಖಚಿತ ಲಾಭದ ಆಸೆ ತೋರಿಸುತ್ತಿದೆ.",
        "ta": "நம்ப முடியாத தினசரி வருமானம், உடனடி கடன் அல்லது உறுதியான லாபத்தை விளம்பரப்படுத்துகிறது.",
        "te": "అసాధ్యమైన రోజువారీ ఆదాయం, తక్షణ రుణాలు లేదా ఖచ్చితమైన లాభాలను ప్రచారం చేస్తోంది.",
        "hi": "यह अवास्तविक दैनिक कमाई, तुरंत लोन या पक्के मुनाफे का वादा कर रहा है।",
        "tcy": "ಉಂದು ನಂಬೆರೆ ಆವಂದಿ ದಿನತ ಸಂಪಾದನೆ, ತಕ್ಷಣದ ಸಾಲೊ ಅತ್ತ್‌ಡ ಖಚಿತ ಲಾಭೊದ ಆಸೆ ತೋಜಾವೊಂದು ಉಂಡು.",
    },
    "shortened_url": {
        "en": "It contains a shortened link that hides the real website address.",
        "kn": "ಇದು ನಿಜವಾದ ವೆಬ್‌ಸೈಟ್ ವಿಳಾಸವನ್ನು ಮರೆಮಾಡುವ ಚಿಕ್ಕ (shortened) ಲಿಂಕ್ ಹೊಂದಿದೆ.",
        "ta": "உண்மையான இணையதள முகவரியை மறைக்கும் சுருக்கப்பட்ட இணைப்பு (shortened link) இதில் உள்ளது.",
        "te": "ఇది అసలు వెబ్‌సైట్ చిరునామాను దాచే షార్ట్ లింక్‌ను కలిగి ఉంది.",
        "hi": "इसमें एक छोटा (shortened) लिंक है जो असली वेबसाइट का पता छुपाता है।",
        "tcy": "ಉಂದೆಟ್ ನಿಜವಾಯಿನ ವೆಬ್‌ಸೈಟ್ ವಿಳಾಸೊನು ದೆಂಗಾವುನ ಎಲ್ಯ (shortened) ಲಿಂಕ್ ಉಂಡು.",
    },
    "ip_url": {
        "en": "The link uses a raw IP number instead of an official company website name.",
        "kn": "ಲಿಂಕ್ ಅಧಿಕೃತ ವೆಬ್‌ಸೈಟ್ ಹೆಸರಿನ ಬದಲು ಸಂಖ್ಯೆಗಳ IP ವಿಳಾಸವನ್ನು ಬಳಸುತ್ತಿದೆ.",
        "ta": "இணைப்பு அதிகாரப்பூர்வ பெயருக்குப் பதிலாக IP எண்ணைப் பயன்படுத்துகிறது.",
        "te": "ఈ లింక్ అధికారిక పేరుకు బదులుగా IP నంబర్‌ను ఉపయోగిస్తోంది.",
        "hi": "लिंक आधिकारिक वेबसाइट नाम के बजाय सीधे IP नंबर का उपयोग कर रहा है।",
        "tcy": "ಈ ಲಿಂಕ್ ಅಧಿಕೃತ ವೆಬ್‌ಸೈಟ್ ಪುದರ್‌ದ ಬದಲಗ್ ಸಂಖ್ಯೆಲೆನ IP ವಿಳಾಸೊನು ಬಳಕೆ ಮಲ್ತೊಂದು ಉಂಡು.",
    },
    "suspicious_tld": {
        "en": "The website uses an unusual domain ending often used by scammers.",
        "kn": "ಈ ವೆಬ್‌ಸೈಟ್ ಸಾಮಾನ್ಯವಾಗಿ ವಂಚಕರು ಬಳಸುವ ಅನುಮಾನಾಸ್ಪದ ಡೊಮೇನ್ ಹೆಸರನ್ನು ಹೊಂದಿದೆ.",
        "ta": "மோசடியாளர்கள் அடிக்கடி பயன்படுத்தும் சந்தேகத்திற்கிடமான டொமைன் பெயரை கொண்டுள்ளது.",
        "te": "మోసగాళ్లు తరచుగా ఉపయోగించే అనుమానాస్పద డొமைన్ పేరును ఇది కలిగి ఉంది.",
        "hi": "यह वेबसाइट एक संदिग्ध डोमेन एक्सटेंशन का उपयोग कर रही है जिसका इस्तेमाल अक्सर ठग करते हैं।",
        "tcy": "ಈ ವೆಬ್‌ಸೈಟ್ ಮೋಸಗಾರೆರ್ ಜಾಸ್ತಿ ಬಳಕೆ ಮಲ್ಪುನ ಸಂಶಯಾಸ್ಪದ ಡೊಮೇನ್ ಪುದರ್‌ನ್ ಹೊಂದ್‌ದ್ ಉಂಡು.",
    },
    "phishing_keywords": {
        "en": "The web link includes sensitive words like login, verify, KYC, or refund.",
        "kn": "ಲಿಂಕ್‌ನಲ್ಲಿ login, verify, KYC ಅಥವಾ refund ನಂತಹ ಅನುಮಾನಾಸ್ಪದ ಪದಗಳಿವೆ.",
        "ta": "இணைப்பில் login, verify, KYC அல்லது refund போன்ற முக்கிய சொற்கள் உள்ளன.",
        "te": "లింక్‌లో login, verify, KYC లేదా refund వంటి అనుమానాస్పద పదాలు ఉన్నాయి.",
        "hi": "वेब लिंक में login, verify, KYC या refund जैसे संवेदनशील शब्द शामिल हैं।",
        "tcy": "ಈ ಲಿಂಕ್‌ಡ್ login, verify, KYC ಅತ್ತ್‌ಡ refund ಲೆಕ್ಕದ ಸಂಶಯದ ಶಬ್ದೊಲು ಉಂಡು.",
    },
    "malformed_url": {
        "en": "The URL format is invalid or disguised, which is commonly used in phishing.",
        "kn": "ಈ ಲಿಂಕ್‌ನ ವಿಳಾಸ ತಪ್ಪಾಗಿದೆ ಅಥವಾ ಮರೆಮಾಡಲಾಗಿದೆ, ಇದನ್ನು ಫಿಶಿಂಗ್‌ನಲ್ಲಿ ಬಳಸಲಾಗುತ್ತದೆ.",
        "ta": "இந்த URL வடிவம் தவறானது அல்லது மறைக்கப்பட்டுள்ளது, இது மோசடியில் பயன்படுத்தப்படுகிறது.",
        "te": "ఈ URL ఫార్మాట్ చెల్లనిది లేదా దాచబడింది, ఇది తరచుగా ఫిషింగ్‌లో ఉపయోగించబడుతుంది.",
        "hi": "इस URL का फॉर्मेट गलत या छुपाया हुआ है, जिसका उपयोग अक्सर फ़िशिंग में किया जाता है।",
        "tcy": "ಈ ಲಿಂಕ್‌ದ ವಿಳಾಸೊ ತಪ್ಪಾದ್ ಉಂಡು ಅತ್ತ್‌ಡ ದೆಂಗಾದ್ ಉಂಡು, ಉಂದೆನ್ ಮೋಸೊಗು ಬಳಕೆ ಮಲ್ಪುವೆರ್.",
    },
}

SAFE_SUMMARY = {
    "en": "No major scam patterns were detected. However, always stay cautious before clicking unknown links or sharing personal details.",
    "kn": "ಯಾವುದೇ ಪ್ರಮುಖ ವಂಚನೆ ಲಕ್ಷಣಗಳು ಕಂಡುಬಂದಿಲ್ಲ. ಆದರೂ ಅಪರಿಚಿತ ಲಿಂಕ್‌ಗಳನ್ನು ಕ್ಲಿಕ್ ಮಾಡುವ ಮುನ್ನ ಎಚ್ಚರಿಕೆಯಿಂದಿರಿ.",
    "ta": "பெரிய மோசடி அறிகுறிகள் எதுவும் கண்டறியப்படவில்லை. இருப்பினும் தெரியாத இணைப்புகளைத் திறக்கும் முன் கவனமாக இருங்கள்.",
    "te": "పెద్ద మోసపూరిత లక్షణాలు ఏవీ కనుగొనబడలేదు. అయినప్పటికీ తెలియని లింక్‌లను క్లిక్ చేసే ముందు జాగ్రత్తగా ఉండండి.",
    "hi": "कोई बड़ा धोखाधड़ी पैटर्न नहीं मिला। फिर भी, अनजान लिंक पर क्लिक करने या निजी जानकारी साझा करने से पहले सावधान रहें।",
    "tcy": "ಯಾವುದೇ ಮಲ್ಲ ಮೋಸದ ಲಕ್ಷಣೊಲು ತೋಜ್‌ದಿಜ್ಜಿ. ಆಂಡಲಾ ಗೊತ್ತಿಜಂದಿ ಲಿಂಕ್‌ನ್ ಕ್ಲಿಕ್ ಮಲ್ಪುನ ದುಂಬು ಜಾಗ್ರತೆ ವಹಿಸಲೆ.",
}

HEADER_TEMPLATES = {
    "en": "Assessment: {risk} (Score: {score}/100). ",
    "kn": "ಪರಿಶೀಲನೆ ಫಲಿತಾಂಶ: {risk} (ಸ್ಕೋರ್: {score}/100). ",
    "ta": "மதிப்பீடு: {risk} (மதிப்பெண்: {score}/100). ",
    "te": "అంచనా: {risk} (స్కోరు: {score}/100). ",
    "hi": "मूल्यांकन: {risk} (स्कोर: {score}/100). ",
    "tcy": "ಪರಿಶೀಲನೆ ಫಲಿತಾಂಶೊ: {risk} (ಸ್ಕೋರ್: {score}/100). ",
}

ADVICE_TEMPLATES = {
    "en": "Safety Advice: Do not click links, do not share OTPs, verify directly with your bank/official app, and report cyber fraud at 1930 (cybercrime.gov.in).",
    "kn": "ಸುರಕ್ಷತಾ ಸಲಹೆ: ಲಿಂಕ್ ಕ್ಲಿಕ್ ಮಾಡಬೇಡಿ, OTP ಹಂಚಿಕೊಳ್ಳಬೇಡಿ, ಅಧಿಕೃತ ಬ್ಯಾಂಕ್ ಆ್ಯಪ್ ಮೂಲಕ ಪರಿಶೀಲಿಸಿ, ಮತ್ತು ಸೈಬರ್ ವಂಚನೆ ದೂರು ನೀಡಲು 1930 ಗೆ ಕರೆ ಮಾಡಿ.",
    "ta": "பாதுகாப்பு அறிவுரை: இணைப்பை கிளிக் செய்யாதீர்கள், OTP பகிராதீர்கள், அதிகாரப்பூர்வ வங்கி செயலியில் சரிபாருங்கள், சைபர் புகார்க்கு 1930 எண்ணை அழைக்கவும்.",
    "te": "భద్రతా సూచన: లింక్‌లపై క్లిక్ చేయవద్దు, OTP పంచుకోవద్దు, అధికారిక బ్యాంక్ యాప్‌లో తనిఖీ చేయండి, సైబర్ మోసం ఫిర్యాదు కోసం 1930 కు కాల్ చేయండి.",
    "hi": "सुरक्षा सलाह: लिंक पर क्लिक न करें, OTP साझा न करें, सीधे अपने बैंक/आधिकारिक ऐप से जांच करें, और साइबर धोखाधड़ी की शिकायत 1930 पर करें।",
    "tcy": "ಸುರಕ್ಷತೆ ಸಲಹೆ: ಲಿಂಕ್ ಕ್ಲಿಕ್ ಮಲ್ಪೊಡ್ಚಿ, OTP ಪಟ್ಟೊಣೊಡ್ಚಿ, ಅಧಿಕೃತ ಬ್ಯಾಂಕ್ ಆ್ಯಪ್‌ಡ್ ಪರೀಕ್ಷೆ ಮಲ್ಪುಲೆ, ಸೈಬರ್ ಮೋಸದ ದೂರು ಕೊರೆರೆ 1930 ಗ್ ಕಾಲ್ ಮಲ್ಪುಲೆ.",
}


def build_explanations(risk_level: str, risk_score: int, signal_keys: list):
    results = {}
    for lang in SUPPORTED_LANGS:
        risk_label = RISK_LABELS[lang].get(risk_level, risk_level)
        parts = [HEADER_TEMPLATES[lang].format(risk=risk_label, score=risk_score)]
        matched = False
        for key in signal_keys:
            if key in SIGNAL_EXPLANATIONS:
                parts.append(SIGNAL_EXPLANATIONS[key][lang])
                matched = True
        if not matched:
            parts.append(SAFE_SUMMARY[lang])
        else:
            parts.append(ADVICE_TEMPLATES[lang])
        results[lang] = " ".join(parts)
    return results
