from pathlib import Path
import streamlit as st

st.set_page_config(
    page_title="HAR Project - Flash Flood Monitoring",
    page_icon="🌊",
    layout="wide",
)

st.title("🌊 HAR Project - Flash Flood Monitoring")
st.caption("Central portal for live water-level and stream monitoring dashboards")

# Single banner picture directly under the title (change .jpg to .png if needed)
banner_path = Path("banner.jpg")
if banner_path.exists():
  try:
    st.image(str(banner_path), use_container_width=True)
  except Exception as e:
    st.warning(f"Could not display banner image: {e}")

st.divider()

stations = [
    {
        "name": "Nahal Zin - Ein Maarif",
        "tag": "Station 01",
        "description": "Live water-level time-series graph",
        "url": "https://zineinmaarif-lwjvvb9m7rkf2jm7mwpgrw.streamlit.app/",
    },
    {
        "name": "Nahal Arugot",
        "tag": "Station 02",
        "description": "Live water-level time-series graph",
        "url": "https://water-level-dashboard-rbghy2bwtao6kmpldtc5yq.streamlit.app/",
    },
    {
        "name": "Nahal Omer",
        "tag": "Station 03",
        "description": "Live water-level time-series graph",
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

# Single banner picture directly under the title (change .jpg to .png if needed)
banner_path = Path("banner.jpg")
if banner_path.exists():
  try:
    st.image(str(banner_path), use_container_width=True)
  except Exception as e:
    st.warning(f"Could not display banner image: {e}")

st.divider()

st.info(
    "Each station runs on its own Streamlit app so caching and rate-limit cooldowns "
    "stay isolated per feed."
)
