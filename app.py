import streamlit as st
import pandas as pd
from datetime import datetime
import time

# --- APP CONFIGURATION ---
st.set_page_config(
    page_title="Vintage Doom Ent. Studio Hub",
    page_icon="🎮",
    layout="wide"
)

# --- STYLING (CSS) ---
# This gives the app a "Dark Mode" / Game Dev aesthetic
st.markdown("""
<style>
    .reportview-container {
        background: #0e1117;
    }
    .main-header {
        font-family: 'Courier New', monospace;
        color: #ff4b4b;
        text-align: center;
    }
    .sidebar .sidebar-content {
        background-image: linear-gradient(#2e7bcf,#2e7bcf);
        color: white;
    }
</style>
""", unsafe_allow_html=True)

# --- SESSION STATE INITIALIZATION ---
# This keeps your data alive while you use the app
if 'projects' not in st.session_state:
    st.session_state['projects'] = [
        {"Task": "Design Main Character", "Category": "Character Model", "Status": "In Progress"},
        {"Task": "Write Intro Script", "Category": "Narrative", "Status": "To Do"},
    ]
if 'notes' not in st.session_state:
    st.session_state['notes'] = []

# --- SIDEBAR NAVIGATION ---
st.sidebar.title("💀 Vintage Doom")
st.sidebar.subheader("Dev Studio Hub")
menu = st.sidebar.radio(
    "Go to:",
    ("Home / Landing Page", "The Forge (Art Gen)", "Pipeline (Tracker)", "The Vault (Notes)")
)

# --- PAGE 1: LANDING PAGE ---
if menu == "Home / Landing Page":
    st.markdown("<h1 class='main-header'>VINTAGE DOOM ENTERTAINMENT</h1>", unsafe_allow_html=True)
    st.markdown("---")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.header("About Us")
        st.write("""
        **Vintage Doom Entertainment** is a premier software design & development studio.
        We specialize in environmental storytelling, high-fidelity asset creation,
        and immersive game design.
        """)
        st.info("Current Status: OPEN FOR BUSINESS")

    with col2:
        st.header("Our Services")
        st.write("✅ Concept Art & Storyboarding")
        st.write("✅ 3D Character & Environment Modeling")
        st.write("✅ Level Design & Mapping")
        st.write("✅ Narrative Design")

    st.markdown("---")
    st.caption("© 2025 Vintage Doom Entertainment. All Rights Reserved.")

# --- PAGE 2: THE FORGE (ART GENERATION) ---
elif menu == "The Forge (Art Gen)":
    st.header("🎨 The Forge: Asset Generator")
    st.write("Generate high-quality concepts for characters, maps, and vehicles.")
    
    # Inputs
    art_category = st.selectbox("Asset Category", ["Character", "Environment", "Vehicle", "Weapon", "Map/Level"])
    prompt = st.text_area("Describe the asset (e.g., 'Cyberpunk detective in a rainy neon city')")
    
    if st.button("Generate Asset"):
        if prompt:
            with st.spinner(f"Rendering {art_category} based on prompt..."):
                # SIMULATION OF API CALL
                # In a real scenario, you would call OpenAI or Stable Diffusion here.
                time.sleep(3) 
                
            st.success("Generation Complete!")
            # Placeholder image for demonstration
            st.image("https://placehold.co/600x400?text=AI+Generated+Art+Placeholder", 
                     caption=f"Generated Concept: {prompt}")
            
            st.download_button("Download Asset", "placeholder_data", file_name="concept_art.png")
        else:
            st.warning("Please enter a description first.")

# --- PAGE 3: PIPELINE (PROJECT TRACKER) ---
elif menu == "Pipeline (Tracker)":
    st.header("🚀 Development Pipeline")
    
    # Input for new task
    with st.expander("Add New Task", expanded=True):
        col1, col2 = st.columns(2)
        with col1:
            new_task = st.text_input("Task Name")
            new_cat = st.selectbox("Department", ["Design", "Art", "Code", "Audio", "QA"])
        with col2:
            new_status = st.selectbox("Status", ["To Do", "In Progress", "Done"])
            if st.button("Add Task"):
                st.session_state['projects'].append({
                    "Task": new_task, "Category": new_cat, "Status": new_status
                })
                st.rerun()

    # Display Data
    st.subheader("Current Sprint")
    if st.session_state['projects']:
        df = pd.DataFrame(st.session_state['projects'])
        st.dataframe(df, use_container_width=True)
    else:
        st.write("No active tasks.")

# --- PAGE 4: THE VAULT (NOTES & UPLOADS) ---
elif menu == "The Vault (Notes)":
    st.header("🗄️ The Vault: Design Docs & Uploads")
    
    # File Uploader
    uploaded_file = st.file_uploader("Upload Design Document or Sketch", type=['png', 'jpg', 'txt', 'pdf'])
    if uploaded_file is not None:
        st.success(f"File '{uploaded_file.name}' uploaded to Local Session!")
        # Code to save file to a specific folder would go here
    
    st.markdown("---")
    
    # Quick Note Taker
    st.subheader("Quick Scratchpad")
    note_title = st.text_input("Note Title")
    note_content = st.text_area("Messy Design Notes...")
    
    if st.button("Save Note"):
        st.session_state['notes'].append(f"**{note_title}:** {note_content} ({datetime.now().strftime('%H:%M')})")
        st.success("Note Saved!")
        
    # Display Notes
    st.markdown("### Saved Notes")
    for note in st.session_state['notes']:
        st.markdown(f"> {note}")
