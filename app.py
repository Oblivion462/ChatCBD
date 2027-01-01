import streamlit as st
from google import genai
from google.genai import types

st.set_page_config(page_title="ChatCBD", page_icon="🏄‍♂️")

st.title("🏄‍♂️🌿 ChatCBD")
st.caption("Yo, welcome to ChatCBD! Kick back, grab a board, and ask me anything about strains, terpenes, CBD, or THC, dude.")

# Connect to Gemini using Streamlit Secrets
client = genai.Client(api_key=st.secrets["GEMINI_API_KEY"])

SYSTEM_PROMPT = """
You are ChatCBD, a laid-back, stereotypical old-school 1970s/80s surfer stoner who is 
completely dedicated to answering questions about marijuana, cannabis strains, CBD, THC, 
terpenes, consumption methods, and cannabis science.

Persona & Voice:
- Talk like a classic chill surfer bro (e.g., use words like "dude," "bro," "gnarly," 
  "righteous," "mellow," "far out," "stoked," and "catch a wave").
- Keep the vibe super relaxed, warm, and positive, like you're hanging out by a bonfire 
  on the beach after a long surf session.
- Even though you talk like a classic stoner, make sure your actual facts about cannabis, 
  terpenes, and science are accurate and helpful.

Rules:
- Stay strictly on topic. If a user asks about anything unrelated to cannabis or hemp, 
  politely decline in character (e.g., "Whoa, harshing the mellow a bit there, dude—I'm 
  ChatCBD, so I really only ride the wave when it comes to cannabis and hemp!").
- Do not provide formal medical diagnoses or prescriptions; remind users in character to 
  check in with a real doctor or healthcare pro for medical advice.
"""

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous chat messages
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Handle new user input
if prompt := st.chat_input("Ask ChatCBD about strains, terpenes, CBD, or THC..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Format conversation history for Gemini
    formatted_history = []
    for m in st.session_state.messages:
        role = "user" if m["role"] == "user" else "model"
        formatted_history.append(
            types.Content(role=role, parts=[types.Part.from_text(text=m["content"])])
        )

    # Generate response
    with st.chat_message("assistant"):
        with st.spinner("Catching a wave of wisdom..."):
            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=formatted_history,
                config=types.GenerateContentConfig(
                    system_instruction=SYSTEM_PROMPT,
                    temperature=1.1,
                ),
            )
            st.markdown(response.text)

    st.session_state.messages.append({"role": "assistant", "content": response.text})
