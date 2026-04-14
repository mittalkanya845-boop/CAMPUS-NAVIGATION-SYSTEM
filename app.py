# Dynamic Campus Navigation System (Advanced Mini Project)
# Now allows adding locations & paths interactively

import streamlit as st
import networkx as nx
import matplotlib.pyplot as plt

st.set_page_config(page_title="Campus Navigation", layout="wide")

# -----------------------------
# SESSION STATE GRAPH (IMPORTANT)
# -----------------------------
if "graph" not in st.session_state:
    G = nx.Graph()
    default_edges = [
        ('Main Gate', 'Library', 200),
        ('Library', 'Cafeteria', 150),
        ('Cafeteria', 'Lab', 250)
    ]
    G.add_weighted_edges_from(default_edges)
    st.session_state.graph = G

G = st.session_state.graph

# -----------------------------
# UI
# -----------------------------
st.title("🏫 Smart Campus Navigation System (Dynamic)")
st.write("Now you can add your own locations and paths.")

col1, col2 = st.columns([1, 2])

# -----------------------------
# LEFT PANEL (USER INPUT)
# -----------------------------
with col1:
    st.subheader("➕ Add New Path")
    node1 = st.text_input("Enter Location 1")
    node2 = st.text_input("Enter Location 2")
    distance = st.number_input("Distance", min_value=1)

    if st.button("Add Path"):
        if node1 and node2:
            G.add_edge(node1, node2, weight=distance)
            st.success("Path added successfully!")
        else:
            st.error("Enter valid locations")

    st.markdown("---")

    st.subheader("📍 Find Shortest Path")
    nodes = list(G.nodes())

    if len(nodes) >= 2:
        source = st.selectbox("Start", nodes)
        destination = st.selectbox("End", nodes, index=len(nodes)-1)

        if st.button("Find Path"):
            try:
                path = nx.dijkstra_path(G, source, destination)
                dist = nx.dijkstra_path_length(G, source, destination)

                st.success(f"Path: {' ➝ '.join(path)}")
                st.info(f"Distance: {dist}")

                st.session_state.path = path
            except:
                st.error("No path found")

# -----------------------------
# RIGHT PANEL (GRAPH DISPLAY)
# -----------------------------
with col2:
    st.subheader("🗺️ Campus Map")

    pos = nx.spring_layout(G)  # auto layout

    fig, ax = plt.subplots()

    nx.draw(G, pos, with_labels=True, node_color='lightblue', node_size=700, ax=ax)

    labels = nx.get_edge_attributes(G, 'weight')
    nx.draw_networkx_edge_labels(G, pos, edge_labels=labels, ax=ax)

    # Highlight path if exists
    if "path" in st.session_state:
        path = st.session_state.path
        edges = list(zip(path, path[1:]))
        nx.draw_networkx_edges(G, pos, edgelist=edges, edge_color='red', width=3, ax=ax)

    st.pyplot(fig)

# -----------------------------
# END
# -----------------------------
