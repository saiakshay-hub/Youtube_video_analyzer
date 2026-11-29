import streamlit as st
from youtube_video import build_agent

st.title("🎥 Youtube Video Analyzer")

@st.cache_resource
def get_agent():
    return build_agent()

agent = get_agent()

#input
video = st.text_input("Enter URL")
btn = st.button("analyze")

# print(video)
# print(btn)
if video and btn:
    with st.spinner("Analyzing video"):
        response =agent.run(
            f"Analyze this video: {video}"
        )
    st.markdown("Analyses of video: ")
    st.markdown(response.content)