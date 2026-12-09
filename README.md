# 🛡️ wachi

**Check whether a website is safe before your kids visit it.**

wachi is a malicious-URL detector built to help parents and guardians secure their children's devices. Paste in a link and a machine-learning model trained on more than 420,000 labelled URLs tells you whether it looks **good** or **bad** (phishing or malicious).

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?style=flat-square&logo=scikitlearn&logoColor=white)
![NLTK](https://img.shields.io/badge/NLTK-154F5B?style=flat-square)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=white)
![Accuracy](https://img.shields.io/badge/test_accuracy-97%25-1A6B4E?style=flat-square)

---

## ✨ Features

- 🔗 **Instant URL check.** Enter a website name or full link and get a verdict in a second.
- 🧠 **Machine-learning model** trained on 420,464 real URLs.
- 🖥️ **Simple web app** built with Streamlit, so anyone can use it without touching code.
- 📓 **Full notebook** showing how the data was explored, how the models were compared and how the final model was chosen.

## ⚙️ How it works

```
URL ──► tokenize (letters only) ──► count words (CountVectorizer) ──► Logistic Regression ──► good / bad
```

1. **Tokenize.** Each URL is split into words using only letters, so `secure-login.paypa1-verify.com` becomes `secure`, `login`, `paypa`, `verify`, `com`.
2. **Vectorize.** A bag-of-words model counts those words and removes common English stop words.
3. **Classify.** A Logistic Regression model learns which word patterns appear in malicious URLs.
4. **Serve.** The trained pipeline is saved as `phishing.pkl` and loaded by the Streamlit app.

## 📊 Results

Trained on **420,464 URLs** (344,821 good, 75,643 bad), with about 25% held back for testing.

| Model | Test accuracy |
|---|---|
| Logistic Regression (stemmed words) | 97.1% |
| Multinomial Naive Bayes | 97.1% |
| **Logistic Regression pipeline (final model)** | **97.2%** |

The final pipeline was chosen because it works directly on raw URLs, so the app doesn't need a separate preprocessing step.

## 🚀 Getting started

```bash
git clone https://github.com/jamestheuri/wachi.git
cd wachi
pip install -r requirements.txt
cd project
streamlit run web.py
```

Then open the local address Streamlit prints (usually `http://localhost:8501`), paste a URL and click **Check**.

## 📁 Project structure

```
wachi/
├── project/
│   ├── data.csv          # 420,464 labelled URLs (url, label)
│   ├── project.ipynb     # data exploration, model training and comparison
│   ├── project.py        # the notebook exported as a script
│   ├── phishing.pkl      # trained model pipeline
│   └── web.py            # Streamlit web app
├── requirements.txt
└── README.md
```

## ⚠️ Limitations

- The model looks only at the **text of the URL**, not the content of the page, so a brand-new malicious site with an innocent-looking address may get through.
- It's a **screening aid**, not a guarantee. Keep using browser safety features and parental controls alongside it.

## 🗺️ Roadmap

- [ ] Browser extension that checks links automatically
- [ ] Parent dashboard with a history of blocked sites
- [ ] Mobile app built with Flutter
- [ ] Add page-content features to catch more new threats

## 👤 Author

**James Theuri** · [Portfolio](https://jamestheuri.github.io) · [LinkedIn](https://www.linkedin.com/in/jamestheuri/) · [jamestheuri608@gmail.com](mailto:jamestheuri608@gmail.com)
