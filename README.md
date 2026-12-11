# wachi

wachi checks whether a website looks safe before your kids visit it.

I built it because I wanted a simple way for parents to protect their children online. You paste in a link, and wachi tells you whether the address looks good or bad (phishing or malicious).

## How it works

wachi only looks at the web address, not the page itself.

1. It splits the address into words, using letters only. For example, `secure-login.paypa1-verify.com` becomes `secure`, `login`, `paypa`, `verify` and `com`.
2. It counts those words and leaves out common English words like "the".
3. A Logistic Regression model looks at those counts and decides whether the address is good or bad.

I trained it on 420,464 real web addresses (344,821 good and 75,643 bad). On addresses it hadn't seen before, it got about 97% right. You can see how I explored the data and compared models in `project/project.ipynb`.

## Running it

You need Python 3.

```bash
git clone https://github.com/jamestheuri/wachi.git
cd wachi
pip install -r requirements.txt
cd project
streamlit run web.py
```

Then open the address Streamlit shows you (usually http://localhost:8501), paste a link and click **Check**.

## What I used

Python, scikit-learn, NLTK, pandas and Streamlit.

## Good to know

Because wachi only checks the address, a new harmful site with a normal-looking address can still get through. Use it alongside your browser's safety features and parental controls, not instead of them.

## What I'd like to add next

- A browser extension that checks links for you
- A dashboard where parents can see what was blocked
- A mobile app built with Flutter

James Theuri · [Portfolio](https://jamestheuri.github.io) · [LinkedIn](https://www.linkedin.com/in/jamestheuri/)
