import pickle

import streamlit as st

MODEL_PATH = "phishing.pkl"


@st.cache_resource
def load_model():
    with open(MODEL_PATH, "rb") as f:
        return pickle.load(f)


def predict(url):
    model = load_model()
    return model.predict([url.strip()])[0]


def main():
    st.set_page_config(page_title="wachi · Is this website safe?", page_icon="🛡️")
    st.title("🛡️ wachi")
    st.subheader("Check whether a website is safe to visit")
    st.write("Paste a website name or link below. wachi checks the address against a model trained on more than 420,000 known good and bad URLs.")

    url = st.text_input("Website or URL", placeholder="e.g. example.com/login")

    if st.button("Check", type="primary"):
        if not url.strip():
            st.warning("Please enter a website or URL first.")
            return
        result = predict(url)
        if result == "bad":
            st.error("⚠️ This looks like a malicious or phishing website. It's best not to visit it.")
        else:
            st.success("✅ This website looks safe.")
        st.caption("wachi checks the address only, not the page itself, so it's a screening aid rather than a guarantee.")


if __name__ == "__main__":
    main()
