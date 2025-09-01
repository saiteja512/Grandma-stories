import os
os.environ["XDG_CONFIG_HOME"] = os.path.dirname(__file__)

import streamlit as st
import json
import os
from datetime import datetime

# File to store stories
DATA_FILE = "stories.json"

# Load existing stories
if os.path.exists(DATA_FILE):
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        stories = json.load(f)
else:
    stories = []

st.set_page_config(page_title="Grandma's Stories", page_icon="📖", layout="centered")

st.title("📖 Grandma's Stories")
st.write("Share and preserve folk tales, bedtime stories, and cultural memories in your own language.")

# Story submission form
with st.form("story_form"):
    name = st.text_input("Your Name (optional)")
    language = st.text_input("Language / Dialect")
    story = st.text_area("Write your story here...")
    submitted = st.form_submit_button("Submit Story")

    if submitted and story.strip():
        new_story = {
            "name": name if name else "Anonymous",
            "language": language if language else "Unknown",
            "story": story.strip(),
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        stories.append(new_story)
        with open(DATA_FILE, "w", encoding="utf-8") as f:
            json.dump(stories, f, ensure_ascii=False, indent=2)
        st.success("✅ Your story has been saved!")

st.subheader("🌍 Community Stories")
if stories:
    for s in reversed(stories[-20:]):  # show last 20 stories
        st.markdown(f"**{s['name']}** ({s['language']}) - *{s['timestamp']}*")
        st.write(s['story'])
        st.markdown("---")
else:
    st.info("No stories yet. Be the first to share one!")
