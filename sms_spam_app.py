import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score
import streamlit as st


# 1. Load Dataset
@st.cache_data
def load_data():
    # Using the classic SMS Spam Collection dataset
    url = "https://raw.githubusercontent.com/justmarkham/pycon-2016-tutorial/master/data/sms.tsv"
    df = pd.read_csv(url, sep="\t", header=None, names=["label", "message"])
    return df


df = load_data()

# 2. Preprocessing
df["label_num"] = df["label"].map({"ham": 0, "spam": 1})
X = df["message"]
y = df["label_num"]

# 3. Split data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# 4. Convert text to numeric
vectorizer = CountVectorizer()
X_train_vec = vectorizer.fit_transform(X_train)
X_test_vec = vectorizer.transform(X_test)

# 5. Train model
model = MultinomialNB()
model.fit(X_train_vec, y_train)

# 6. Accuracy
y_pred = model.predict(X_test_vec)
accuracy = accuracy_score(y_test, y_pred)

# --- Streamlit UI ---
st.title("📱 SMS Spam Detection")
st.write(f"Model Accuracy: {accuracy*100:.2f}%")

user_input = st.text_area("Enter your SMS message:")

if st.button("Predict"):
    if user_input.strip() == "":
        st.warning("Please enter a message!")
    else:
        user_vec = vectorizer.transform([user_input])
        prediction = model.predict(user_vec)[0]
        if prediction == 1:
            st.error("🚨 This is a **SPAM** message!")
        else:
            st.success("✅ This is a **HAM** (not spam) message!")
