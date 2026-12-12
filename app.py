import streamlit as st
import google.generativeai as genai

st.set_page_config(page_title="Content Generator", page_icon="✍️")
st.title("✍️ Content Generator")
st.write("Topic likho, template choose karo, content ready!")

API_KEY = "AQ.Ab8RN6L6TuQPVqUJIjl7u-vLJPQ_bEV4-xkJVG9gED6I42sAkg"
genai.configure(api_key=API_KEY)
model = genai.GenerativeModel("gemini-3.5-flash")

TEMPLATES = {
    "Blog Post": "Ek detailed, engaging blog post likho. Headings ke sath.",
    "Instagram Caption": "Ek catchy Instagram caption likho, hashtags ke sath.",
    "Professional Email": "Ek formal, polite professional email likho.",
    "Product Description": "Ek selling wali product description likho."
}

topic = st.text_input("Topic kya hai?", placeholder="e.g. Best Chai in Karachi")
template_name = st.selectbox("Template Choose Karo", list(TEMPLATES.keys()))
tone = st.selectbox("Tone", ["Professional", "Funny", "Friendly", "Motivational", "Formal"])
length = st.selectbox("Length", ["Short", "Medium", "Long"])

if st.button("Generate Content ✨"):
    if not topic:
        st.warning("Pehle topic to likho!")
    else:
        prompt = f"Template: {TEMPLATES[template_name]} Topic: {topic} Tone: {tone} Length: {length}"
        with st.spinner("Generating..."):
            response = model.generate_content(prompt)
            st.success("Ho gaya!")
            st.text_area("Your Content:", response.text, height=300)
        