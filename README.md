# 📩 SMS Spam Detection App

A simple and interactive **Machine Learning web application** that classifies SMS messages as **Spam** or **Ham (Not Spam)** using Natural Language Processing and a Naive Bayes model.

Built with **Python, Scikit-learn, and Streamlit**.


## 🚀 Features

* 🔍 Classifies SMS messages as **Spam or Not Spam**
* ⚡ Fast and lightweight ML model (Naive Bayes)
* 🌐 Interactive **Streamlit UI**
* 📊 Displays model accuracy
* 🧠 Uses text vectorization (Bag of Words)


## 🛠️ Tech Stack

* Python 🐍
* Streamlit 🎨
* Scikit-learn 🤖
* Pandas 📊


## 📂 Project Structure

```
sms-spam-detector/
│── app.py                # Main Streamlit app
│── requirements.txt      # Dependencies
│── README.md             # Project documentation
```


## ⚙️ Installation & Setup

### 1️⃣ Clone the repository

```
git clone https://github.com/PrathamDodhiwala/SMS-spam-detection.git
cd SMS-spam-detection
```


### 2️⃣ Install dependencies

```
pip install -r requirements.txt
```

If you don’t have a requirements file, install manually:

```
pip install pandas scikit-learn streamlit
```


### 3️⃣ Run the application

```
streamlit run sms_spam_app.py
```


## 📊 Dataset

* The dataset used is a public SMS dataset.
* Loaded directly from an online source (TSV format).
* Contains labeled messages:

  * **spam**
  * **ham**


## 🧠 How It Works

1. Load SMS dataset
2. Split into training and testing data
3. Convert text into numerical form using **CountVectorizer**
4. Train a **Multinomial Naive Bayes model**
5. Predict whether input message is spam or not
6. Display result in UI


## 🖥️ UI Preview

* Input box for entering SMS
* Predict button
* Output:

  * ✅ Ham (Safe message)
  * ⚠️ Spam message


## 📈 Model Performance

* Accuracy: ~95% (may vary slightly)


## 🔮 Future Improvements

* Add TF-IDF vectorization
* Use advanced models (Logistic Regression / SVM / Deep Learning)
* Add message history tracking
* Deploy on cloud (Streamlit Cloud / Render)
* Improve UI design


## 🤝 Contributing

Contributions are welcome!

1. Fork the repository
2. Create a new branch
3. Commit your changes
4. Submit a pull request


## 📜 License

This project is open-source and available under the **MIT License**.


## 👨‍💻 Author

Pratham Dodhiwala
GitHub: https://github.com/PrathamDodhiwala


## ⭐ Support

If you like this project, give it a ⭐ on GitHub!

