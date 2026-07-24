import streamlit as st
import ollama
import json
from datetime import datetime


st.set_page_config(
    page_title="AI Strategy Agent",
    page_icon="🤖",
    layout="wide"
)


st.markdown("""
<style>

.main {
    background-color: #0e1117;
}

h1 {
    color: #00ff99;
}

.card {
    background-color: #161b22;
    padding: 20px;
    border-radius: 15px;
    border: 1px solid #30363d;
    margin-bottom: 15px;
}

.title {
    font-size: 22px;
    font-weight: bold;
    color: #00ff99;
}

.metric {
    font-size: 30px;
    font-weight: bold;
    color: white;
}

</style>
""", unsafe_allow_html=True)



if "history" not in st.session_state:
    st.session_state.history = []



st.title("🤖 AI Strategy Command Center")

st.write(
    "Advanced AI Mission Analysis Dashboard"
)


with st.sidebar:

    st.header("🎯 Mission Configuration")

    mission = st.text_input(
        "Mission Name",
        "Rescue Operation"
    )


    terrain = st.selectbox(
        "Terrain",
        [
            "Forest",
            "Desert",
            "Mountain",
            "Urban"
        ]
    )


    enemy = st.selectbox(
        "Threat Level",
        [
            "Low",
            "Medium",
            "High"
        ]
    )


    soldiers = st.number_input(
        "Personnel",
        min_value=1,
        value=100
    )


    model = st.selectbox(
        "AI Model",
        [
            "llama3.2"
        ]
    )


col1,col2,col3,col4 = st.columns(4)


with col1:
    st.markdown(
        f"""
        <div class="card">
        <div class="title">Mission</div>
        <div class="metric">{mission}</div>
        </div>
        """,
        unsafe_allow_html=True
    )


with col2:
    st.markdown(
        f"""
        <div class="card">
        <div class="title">Terrain</div>
        <div class="metric">{terrain}</div>
        </div>
        """,
        unsafe_allow_html=True
    )


with col3:
    st.markdown(
        f"""
        <div class="card">
        <div class="title">Threat</div>
        <div class="metric">{enemy}</div>
        </div>
        """,
        unsafe_allow_html=True
    )


with col4:
    st.markdown(
        f"""
        <div class="card">
        <div class="title">Team Size</div>
        <div class="metric">{soldiers}</div>
        </div>
        """,
        unsafe_allow_html=True
    )


if st.button(
    "🚀 Generate AI Strategy",
    use_container_width=True
):

    prompt=f"""

Mission:
{mission}

Terrain:
{terrain}

Threat Level:
{enemy}

Personnel:
{soldiers}


Generate a professional report:

STRATEGY:
...

RESOURCES:
...

ROUTE:
...

"""


    with st.spinner(
        "🤖 AI analyzing mission..."
    ):

        result = ollama.chat(
            model=model,
            messages=[
                {
                    "role":"user",
                    "content":prompt
                }
            ]
        )


    answer=result["message"]["content"]


    st.session_state.history.append(
        {
            "time":datetime.now().strftime("%H:%M:%S"),
            "mission":mission,
            "report":answer
        }
    )


    st.success("Analysis Completed")

    st.header("📋 AI Mission Report")


    st.markdown(
        f"""
        <div class="card">
        {answer}
        </div>
        """,
        unsafe_allow_html=True
    )


    data={
        "mission":mission,
        "terrain":terrain,
        "threat":enemy,
        "personnel":soldiers,
        "report":answer
    }


    st.download_button(
        "📥 Download JSON",
        json.dumps(data,indent=4),
        "AI_Report.json",
        "application/json"
    )


st.divider()

st.header("🧠 Mission History")


for item in st.session_state.history:

    with st.expander(
        f"{item['time']} | {item['mission']}"
    ):

        st.write(
            item["report"]
        )
