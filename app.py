import streamlit as st
import google.generativeai as genai

st.set_page_config(page_title="AI Greeting Assistant", page_icon="💌", layout = "wide")

try:
    api_key = st.secrets["GEMINI_API_KEY"]
except KeyError:
    st.error("Gemini API key not found")
    st.stop()

# Configure and Initialise the Gemini Model
genai.configure(api_key=api_key)
model = genai.GenerativeModel("gemini-2.5-flash")

# UI Part
st.markdown("""
<h1 style='text-align:center; color:#FF69B4; font-family: "Arial", cursive, sans-serif;'>
💌 AI Greeting Card Assistant
</h1>
""", unsafe_allow_html=True)

st.write("Create beautiful personalised greeting cards using AI.")
st.write("Welcome to the AI Greeting Card Assistant. Whether it is your best friend, colleague, partner, "
"or just someone who you feel obligated to give a gift (and unfortunately a card as well)."
"Regardless of anything, we are here to help!")

st.write("### How it works")
st.write("- Type your message")
st.write("- Click generate")
st.write("- Get your AI card!")
st.write("- And tell your friends about it!")

def reset_fields():
    st.session_state.occasion = ""
    st.session_state.person = ""
    st.session_state.tone = "Formal"

occasion = st.text_input("Enter the occasion", key="occasion")
person = st.text_input("Enter the recipient's name", key="person")
tone = st.selectbox("Select the tone of the message", ["Formal", "Casual", "Funny", "Heartfelt"])

col1, col2 = st.columns(2)

with col1:
    generate = st.button("Generate Greeting Card")

with col2:
    st.button("Reset", on_click=reset_fields)

if generate:
    if not occasion or not person:
        st.write("Please fill in all the fields and click 'Generate Greeting Card'")

    else:
        prompt = f"""
              You are a professional greeting card writer, who has been praised for your creativity and ability to craft heartfelt messages.
              Your task is to write a {tone.lower()} greeting card message for {person} on the occasion of {occasion}.
              The message should be concise, engaging, and evoke the right emotions. Please ensure that the message is appropriate 
              for the occasion and reflects the tone specified. Make sure to follow these requirements:
              
              - The message should be between 50 to 100 words.
              - Make sure to avoid overused and generic phrases
              - End with a thoughtful closing
              - Aim for originality and creativity in your writing
              - Avoid using big words or complex sentence structures

              """


        with st.spinner("Generating your greeting card..."):
            response = model.generate_content(prompt)
        st.subheader("💌 Your AI Generated Greeting Card")
        st.markdown(response.text)

        st.markdown

