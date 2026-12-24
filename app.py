import streamlit as st

st.set_page_config(
    page_title="Hydrology Monitoring Hub",
    page_icon="🌊",
    layout="wide",
)

st.title("🌊 Hydrology Monitoring Hub")
st.caption("Central portal for live water-level and stream monitoring dashboards.")

st.divider()

stations = [
    {
        "name": "Zinein Maarif",
        "tag": "Station 01",
        "description": "Live water-level time-series graph and monitoring view.",
        "url": "https://zineinmaarif-lwjvvb9m7rkf2jm7mwpgrw.streamlit.app/",
    },
    {
        "name": "Nachal Arugot (Water Level Dashboard)",
        "tag": "Station 02",
        "description": "LL sensor readings with 48-hour default window and custom date ranges.",
        "url": "https://water-level-dashboard-rbghy2bwtao6kmpldtc5yq.streamlit.app/",
    },
    {
        "name": "Nahal Omer",
        "tag": "Station 03",
        "description": "Stream monitoring graph and station telemetry dashboard.",
        "url": "https://nahalomer-lglg6muu8asiwpuaq5htyy.streamlit.app/",
    },
]

# Sidebar quick links
st.sidebar.title("Stations")
for station in stations:
    st.sidebar.link_button(station["name"], station["url"], use_container_width=True)

# Main card grid
cols = st.columns(3, gap="large")
for col, station in zip(cols, stations):
    with col:
        with st.container(border=True):
            st.badge(station["tag"])
            st.subheader(station["name"])
            st.write(station["description"])
            st.link_button(
                f"Open {station['name']}",
                station["url"],
                use_container_width=True,
                type="primary",
            )

st.divider()
st.info(
    "Each station runs on its own Streamlit app so caching and rate-limit cooldowns "
    "stay isolated per feed."
)
