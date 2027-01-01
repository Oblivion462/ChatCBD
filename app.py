import streamlit as st
from google import genai
from google.genai import types

st.set_page_config(page_title="ChatCBD | Cosmic Dispensary", page_icon="☮️")

# Classic 70s Headshop / Blacklight Poster CSS
st.markdown("""
<style>
@import url('https://googleapis.com');

with st.sidebar:
    user_location = st.text_input(
        "Your City or ZIP Code",
        placeholder="e.g., Denver, CO or 80202"
    )


/* Subtle blacklight radial glow background */
.stApp {
    background: radial-gradient(circle at top, #2B104A 0%, #12081D 60%, #09040F 100%);
}

/* Groovy retro title */
h1 {
    font-family: 'Bungee Shade', cursive !important;
    background: linear-gradient(90deg, #FF5E00, #FFD500, #39FF14, #00F0FF, #FF00AA);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    text-align: center;
    letter-spacing: 2px;
    padding-bottom: 10px;
}

/* Subtitle / caption styling */
.stCaption {
    font-family: 'Courier Prime', monospace !important;
    color: #FFB347 !important;
    text-align: center;
    font-size: 1rem !important;
}

/* Neon-bordered chat bubbles */
[data-testid="stChatMessage"] {
    background-color: rgba(31, 14, 51, 0.85);
    border: 1px solid #8A2BE2;
    border-radius: 16px;
    box-shadow: 0 0 12px rgba(138, 43, 226, 0.35);
    padding: 12px 16px;
    margin-bottom: 10px;
}

/* Warm typewriter font for chat text */
[data-testid="stChatMessage"] p {
    font-family: 'Courier Prime', monospace !important;
    color: #F5E6CA;
    font-size: 1.02rem;
}

/* Glowing chat input box */
[data-testid="stChatInput"] textarea {
    font-family: 'Courier Prime', monospace !important;
    border: 2px solid #39FF14 !important;
    background-color: #1A0B2E !important;
    color: #F5E6CA !important;
}
</style>
""", unsafe_allow_html=True)

st.title("☮️ ChatCBD 🌿")
st.caption("✨ Step behind the beaded curtain, man. Ask about strains, terpenes, CBD, or THC ✨")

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

# Display previous chat messages with custom avatars
for msg in st.session_state.messages:
    avatar = "🕶️" if msg["role"] == "user" else "🌿"
    with st.chat_message(msg["role"], avatar=avatar):
        st.markdown(msg["content"])

# Handle new user input
if prompt := st.chat_input("Pass a question across the counter, dude..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user", avatar="🕶️"):
        st.markdown(prompt)
        if prompt := st.chat_input("Ask about strains..."):
    # Show the user's original message in the chat UI
    with st.chat_message("user"):
        st.markdown(prompt)

    # Attach their location behind the scenes so Gemini searches locally
    search_prompt = (
        f"{prompt} (Search near: {user_location})" if user_location else prompt
    )

    # Send `search_prompt` to Gemini with GoogleSearch() enabled
    response = st.session_state.chat.send_message(search_prompt)


    formatted_history = []
    for m in st.session_state.messages:
        role = "user" if m["role"] == "user" else "model"
        formatted_history.append(
            types.Content(role=role, parts=[types.Part.from_text(text=m["content"])])
        )

    with st.chat_message("assistant", avatar="🌿"):
        with st.spinner("Checking the blacklight archives..."):
            response = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=formatted_history,
                config=types.GenerateContentConfig(
                    system_instruction=SYSTEM_PROMPT,
                    temperature=1.1,
                ),
            )
            st.markdown(response.text)

    st.session_state.messages.append({"role": "assistant", "content": response.text})
