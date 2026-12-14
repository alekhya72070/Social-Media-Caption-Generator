
import streamlit as st
import random

# ---------------- PAGE CONFIGURATION ----------------

st.set_page_config(
    page_title="Social Media Caption Generator",
    page_icon="✨",
    layout="wide"
)

# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #f5f3ff, #eef2ff);
}

.main-title {
    text-align: center;
    font-size: 38px;
    font-weight: bold;
    color: #5b21b6;
}

.subtitle {
    text-align: center;
    color: #64748b;
    font-size: 17px;
}

div.stButton > button {
    background: #6d28d9;
    color: white;
    border-radius: 10px;
    border: none;
    padding: 10px;
    font-weight: bold;
}

div.stButton > button:hover {
    background: #4c1d95;
    color: white;
}

</style>
""", unsafe_allow_html=True)

# ---------------- CAPTION DATABASE ----------------

captions = {
    "Funny": [
        "😂 {topic} and a little bit of madness!",
        "Who needs a perfect day when you have {topic}? 😜",
        "Warning: {topic} may cause unlimited smiles! 🤣",
        "Life is short, enjoy {topic} and laugh more! 😎"
    ],

    "Professional": [
        "Discover the possibilities of {topic}. Stay inspired!",
        "Excellence begins with {topic}. Let's grow together.",
        "Explore new opportunities and achieve more with {topic}.",
        "Creating value and making a difference through {topic}."
    ],

    "Motivational": [
        "Believe in yourself and achieve greatness with {topic}! 💪",
        "Every small step with {topic} brings you closer to success.",
        "Dream big, work hard, and never give up! ✨",
        "Your journey starts today. Make {topic} count!"
    ],

    "Creative": [
        "🎨 A little creativity, a lot of {topic}!",
        "Let your imagination shine through {topic}! 🌈",
        "Turning ordinary moments into extraordinary memories with {topic}.",
        "✨ Think differently. Create beautifully. Explore {topic}."
    ],

    "Friendly": [
        "Hey everyone! ❤️ Let's enjoy {topic} together!",
        "Sharing a little happiness with you all: {topic}! 😊",
        "What's your favorite thing about {topic}? Tell us below! 💬",
        "Good vibes and happy moments with {topic}! 🥰"
    ]
}

# ---------------- CAPTION GENERATOR ----------------

def generate_captions(topic, tone, platform, count):

    if tone == "All":
        available_captions = []

        for caption_list in captions.values():
            available_captions.extend(caption_list)

    else:
        available_captions = captions[tone]

    selected_captions = random.sample(
        available_captions,
        min(count, len(available_captions))
    )

    hashtags = "#" + "".join(
        word.capitalize()
        for word in topic.split()
        if word.isalnum()
    )

    results = []

    for caption in selected_captions:

        final_caption = caption.format(topic=topic)

        final_hashtags = (
            f"{hashtags} #{platform.capitalize()}"
        )

        results.append({
            "caption": final_caption,
            "hashtags": final_hashtags
        })

    return results

# ---------------- HEADER ----------------

st.markdown(
    '<div class="main-title">✨ Social Media Caption Generator</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Create creative and engaging captions for your social media posts</div>',
    unsafe_allow_html=True
)

st.write("")
st.divider()

# ---------------- INPUT SECTION ----------------

st.subheader("📝 Create Your Caption")

topic = st.text_area(
    "Enter Topic or Image Description",
    placeholder="Example: Summer vacation, New product launch, Birthday celebration...",
    height=110
)

col1, col2 = st.columns(2)

with col1:
    tone = st.selectbox(
        "Choose Caption Tone",
        [
            "Funny",
            "Professional",
            "Motivational",
            "Creative",
            "Friendly",
            "All"
        ]
    )

with col2:
    platform = st.selectbox(
        "Choose Social Media Platform",
        [
            "Instagram",
            "Facebook",
            "LinkedIn",
            "X"
        ]
    )

count = st.slider(
    "Number of Captions",
    min_value=1,
    max_value=10,
    value=4
)

st.write("")

# ---------------- GENERATE BUTTON ----------------

if st.button("✨ Generate Captions", use_container_width=True):

    if not topic.strip():

        st.warning("Please enter a valid topic or image description.")

    else:

        st.session_state["results"] = generate_captions(
            topic.strip(),
            tone,
            platform,
            count
        )

# ---------------- OUTPUT SECTION ----------------

if "results" in st.session_state:

    st.divider()

    st.subheader("🎉 Your Generated Captions")

    for i, result in enumerate(
        st.session_state["results"],
        start=1
    ):

        with st.container(border=True):

            st.markdown(f"### Caption {i}")

            st.write(result["caption"])

            st.markdown("**Hashtags**")

            st.code(
                result["hashtags"],
                language=None
            )

            copy_text = (
                result["caption"]
                + "\n\n"
                + result["hashtags"]
            )

            st.button(
                "📋 Copy Caption",
                key=f"copy_{i}",
                on_click=lambda text=copy_text: st.session_state.update(
                    copied_caption=text
                )
            )

    if "copied_caption" in st.session_state:

        st.text_area(
            "Your caption is ready to copy (Ctrl + A, Ctrl + C)",
            value=st.session_state["copied_caption"],
            height=100
        )

# ---------------- FOOTER ----------------

st.write("")
st.divider()

st.markdown(
    "<center>Made with ❤️ using Python and Streamlit</center>",
    unsafe_allow_html=True
)
