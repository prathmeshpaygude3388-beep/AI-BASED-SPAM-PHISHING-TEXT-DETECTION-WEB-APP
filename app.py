import streamlit as st
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB

# ---------------- PAGE SETUP ----------------
st.set_page_config(page_title="AI Spam & Phishing Detector", layout="centered")

st.title("🤖 AI Spam & Phishing Text Detector")
st.write("This AI system classifies messages as **Spam/Phishing** or **Legitimate** using Machine Learning.")

# ---------------- DATASET ----------------
spam_texts = [
    "Win a free iPhone now",
    "Congratulations you won a lottery",
    "Your account is suspended click here",
    "Verify your bank account immediately",
    "Limited offer claim your prize now",
    "Urgent update required login now",
    "Reset your password immediately",
    "Claim your free gift card today",
    "Unusual login detected verify identity",
    "Earn money fast work from home"
]

legit_texts = [
    "Meeting scheduled at 10 AM",
    "Project report submission tomorrow",
    "Let's catch up for lunch",
    "Your order has been delivered",
    "Class has been rescheduled to Monday",
    "Please find the attached assignment",
    "Invoice for last month attached",
    "Happy birthday have a great day",
    "Lecture notes have been uploaded",
    "Can we discuss the project today"
]

texts = spam_texts + legit_texts
labels = [1]*len(spam_texts) + [0]*len(legit_texts)  # 1 = Spam, 0 = Legit

# ---------------- MODEL TRAINING ----------------
vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(texts)

model = MultinomialNB()
model.fit(X, labels)

# ---------------- USER INPUT ----------------
st.subheader("📩 Enter Message Text")
user_input = st.text_area("Paste email or message content here:")

if st.button("🔍 Analyze"):
    if user_input.strip() == "":
        st.warning("Please enter some text.")
    else:
        input_vector = vectorizer.transform([user_input])
        prediction = model.predict(input_vector)

        if prediction[0] == 1:
            st.error("⚠ Spam / Phishing Message Detected")
        else:
            st.success("✔ Legitimate Message")

# ---------------- FOOTER ----------------
st.markdown("---")
st.caption("AI-based Cyber Security Project | Spam & Phishing Detection")
