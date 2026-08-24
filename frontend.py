import requests
import streamlit as st

API = "http://127.0.0.1:5000"

st.set_page_config(page_title="Smart Meeting Notes", page_icon="📝", layout="wide")
st.title("📝 Smart Meeting Notes")
st.caption("Local speech-to-text + local LLM meeting summaries")

uploaded = st.file_uploader(
    "Upload a meeting recording",
    type=["wav", "mp3", "m4a"],
    help="WAV is recommended for best compatibility."
)

if uploaded and st.button("Process Meeting", type="primary"):
    with st.spinner("Transcribing and generating notes..."):
        try:
            response = requests.post(
                f"{API}/api/meetings",
                files={"audio": (uploaded.name, uploaded.getvalue(), uploaded.type)},
                timeout=3600
            )
        except requests.RequestException as exc:
            st.error(f"Backend unavailable: {exc}")
            st.stop()

    if response.ok:
        result = response.json()
        summary = result["summary"]
        st.success("Meeting processed successfully.")

        st.subheader("Overview")
        st.write(summary.get("overview", "No overview available."))

        col1, col2 = st.columns(2)
        with col1:
            st.subheader("Decisions")
            for item in summary.get("decisions", []):
                st.markdown(f"- {item}")
            if not summary.get("decisions"):
                st.write("No clear decisions found.")

        with col2:
            st.subheader("Action Items")
            for item in summary.get("action_items", []):
                owner = item.get("owner", "unspecified")
                st.markdown(f"- **{owner}:** {item.get('task', '')}")
            if not summary.get("action_items"):
                st.write("No clear action items found.")

        st.subheader("Key Points")
        for item in summary.get("key_points", []):
            st.markdown(f"- {item}")

        with st.expander("View Full Transcript"):
            st.write(result["transcript"])
    else:
        st.error(response.text)

st.divider()
st.subheader("Previous Meetings")

try:
    history = requests.get(f"{API}/api/meetings", timeout=10).json()
    if history:
        for meeting in history:
            st.write(f"**#{meeting['id']}** — {meeting['filename']} — {meeting['created_at']}")
    else:
        st.info("No meetings processed yet.")
except requests.RequestException:
    st.warning("Start the Flask backend to load meeting history.")
