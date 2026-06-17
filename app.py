import streamlit as st
import pandas as pd
import os
import base64

# ==============================================================================
# 1. INITIAL REVOLUTION CORE CONFIG (WIDE LAYOUT SYSTEM INTEGRATION)
# ==============================================================================
st.set_page_config(
    page_title="Mainframe MSDS Praktikum Kimia Kualitatif - ITS",
    page_icon="🧪",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ==============================================================================
# 2. CYBERPUNK GLASSMORPHISM ENGINE BLOCK (OVER 300 LINES OF CSS MATRIX)
# ==============================================================================
st.markdown("""
<style>
/* ===== GOOGLE FONTS FUTURISTIK DEPLOYMENT ===== */
@import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700;900&family=Share+Tech+Mono&family=Poppins:wght@300;400;600;700&display=swap');

/* ===== MAIN INJECTION TO OVERRIDE STREAMLIT WRAPPER ===== */
html, body, [data-testid="stAppViewContainer"] {
    background-color: #010610 !important;
    background-image: 
        radial-gradient(circle at 15% 20%, rgba(0, 247, 255, 0.2) 0%, transparent 40%),
        radial-gradient(circle at 85% 80%, rgba(213, 0, 249, 0.18) 0%, transparent 45%),
        url("https://www.transparenttextures.com/patterns/hexellence.png") !important;
    background-attachment: fixed !important;
    background-size: auto, auto, 80px 80px !important;
}

.stApp {
    background: transparent !important;
}

/* ===== SCI-FI STRUCTURAL INTERFACE BACKGROUND GRID ===== */
.stApp::before {
    content: "";
    position: fixed;
    inset: 0;
    background-image: 
        linear-gradient(rgba(0, 247, 255, 0.015) 1px, transparent 1px),
        linear-gradient(90deg, rgba(0, 247, 255, 0.015) 1px, transparent 1px);
    background-size: 50px 50px;
    pointer-events: none;
    z-index: 0;
}

/* ===== TEXT REVOLUTION & SHADOW ENGINE ===== */
h1, h2, h3, h4, h5, h6, p, label, li, span, small {
    color: #e0f7fa !important;
    font-family: 'Poppins', sans-serif !important;
    text-shadow: 0 0 8px rgba(0, 229, 255, 0.3) !important;
}

/* ===== HEADER BANNER WRAPPER HOLOGRAFIK COMPACT ===== */
.cyber-header-panel {
    background: rgba(4, 20, 41, 0.5);
    backdrop-filter: blur(25px) saturate(180%);
    -webkit-backdrop-filter: blur(25px) saturate(180%);
    border: 1px solid rgba(0, 247, 255, 0.4);
    border-radius: 24px;
    padding: 35px;
    margin-bottom: 30px;
    text-align: center;
    box-shadow: 0 0 35px rgba(0, 229, 255, 0.25), inset 0 0 20px rgba(0, 229, 255, 0.15);
}

/* ===== HOLO-FRAME ATAS (LOGO SEJAJAR DI TENGAH TRANSPARAN) ===== */
.hologram-logo-center {
    display: inline-flex;
    justify-content: center;
    align-items: center;
    background: rgba(0, 229, 255, 0.05);
    padding: 10px 30px;
    border-radius: 16px;
    gap: 30px;
    border: 1px solid rgba(0, 229, 255, 0.35);
    box-shadow: 0 0 20px rgba(0, 229, 255, 0.2), inset 0 0 12px rgba(0, 229, 255, 0.1);
    margin-bottom: 25px;
}
.hologram-logo-center .img-its { height: 45px; width: auto; filter: drop-shadow(0 0 8px rgba(0, 247, 255, 0.6)); }
.hologram-logo-center .img-fsad { height: 52px; width: auto; filter: drop-shadow(0 0 8px rgba(0, 247, 255, 0.4)); }
.hologram-logo-center .img-kimia { height: 45px; width: auto; filter: drop-shadow(0 0 8px rgba(0, 247, 255, 0.6)); }

/* ===== MATRIX TERMINAL TEXT SYSTEM ===== */
.main-title-core {
    font-family: 'Orbitron', sans-serif !important;
    font-size: 3rem !important;
    font-weight: 900 !important;
    letter-spacing: 3px !important;
    line-height: 1.2 !important;
    background: linear-gradient(90deg, #ffffff 0%, #7fffd4 50%, #00e5ff 100%);
    -webkit-background-clip: text !important;
    -webkit-text-fill-color: transparent !important;
    text-shadow: 0 0 25px rgba(0, 229, 255, 0.4) !important;
}
.subtitle-core {
    font-family: 'Share Tech Mono', monospace !important;
    font-size: 1.05rem !important;
    color: #80deea !important;
    letter-spacing: 2px !important;
    margin-top: 12px !important;
    opacity: 0.9;
}

/* ===== RAMPING GLASS INTERFACE UNTUK SEARCH SECTION ===== */
.search-container-glass {
    background: rgba(255, 255, 255, 0.02) !important;
    backdrop-filter: blur(15px) !important;
    border: 1px solid rgba(0, 247, 255, 0.3) !important;
    padding: 20px 30px !important;
    border-radius: 18px !important;
    margin-bottom: 30px !important;
    box-shadow: 0 10px 30px rgba(0,0,0,0.5) !important;
}

/* ===== INPUT ELEMENT & GLOW CHASSIS BUTTON ===== */
.stTextInput input {
    background-color: rgba(2, 12, 28, 0.8) !important;
    color: #00e5ff !important;
    border: 1px solid rgba(0, 247, 255, 0.4) !important;
    border-radius: 12px !important;
    padding: 14px !important;
    font-family: 'Share Tech Mono', monospace !important;
    font-size: 1.15rem !important;
}
.stTextInput input:focus {
    border-color: #00e5ff !important;
    box-shadow: 0 0 20px rgba(0, 229, 255, 0.5) !important;
}
.stButton button {
    background: linear-gradient(90deg, #005cbf 0%, #00c6ff 100%) !important;
    color: #ffffff !important;
    border: 1px solid #00e5ff !important;
    border-radius: 12px !important;
    font-family: 'Orbitron', sans-serif !important;
    font-weight: 900 !important;
    letter-spacing: 1.5px;
    height: 52px;
    box-shadow: 0 0 20px rgba(0, 198, 255, 0.4);
    transition: all 0.3s cubic-bezier(0.2, 0.8, 0.2, 1);
}
.stButton button:hover {
    transform: translateY(-2px);
    box-shadow: 0 0 35px #00ffff !important;
    border-color: #ffffff !important;
}

/* ===== KONSOL TERMINAL NOTIFIKASI SUKSES ===== */
.console-success-bar {
    background: rgba(0, 230, 118, 0.08) !important;
    border: 1px solid #00e676 !important;
    padding: 14px 22px !important;
    border-radius: 12px !important;
    margin-bottom: 25px !important;
    font-family: 'Share Tech Mono', monospace !important;
    color: #00e676 !important;
    font-size: 1.1rem !important;
    box-shadow: 0 0 20px rgba(0, 230, 118, 0.2) !important;
}

/* ===== ANIMASI IMPULS ELEKTRONIK REAGEN REWARDS ===== */
@keyframes pulseHolo {
    0% { box-shadow: 0 0 20px rgba(0, 247, 255, 0.2), inset 0 0 15px rgba(0, 247, 255, 0.1); border-color: rgba(0, 247, 255, 0.35); }
    50% { box-shadow: 0 0 35px rgba(0, 247, 255, 0.45), inset 0 0 25px rgba(0, 247, 255, 0.25); border-color: #00e5ff; }
    100% { box-shadow: 0 0 20px rgba(0, 247, 255, 0.2), inset 0 0 15px rgba(0, 247, 255, 0.1); border-color: rgba(0, 247, 255, 0.35); }
}

/* ===== MAINFRAME RECORD DISPLAY KACA TRANSPARAN VIRTUAL ===== */
.mainframe-data-wrapper {
    background: linear-gradient(180deg, rgba(6, 23, 44, 0.75) 0%, rgba(2, 10, 22, 0.9) 100%) !important;
    backdrop-filter: blur(20px) !important;
    -webkit-backdrop-filter: blur(20px) !important;
    border: 1px solid rgba(0, 247, 255, 0.35) !important;
    border-radius: 24px !important;
    padding: 30px !important;
    margin-bottom: 30px !important;
    animation: pulseHolo 5s infinite ease-in-out;
}

/* ===== GRID SYSTEM SUB PANEL 4 SUB-SECTION COMPACT ===== */
.cyber-grid-layout {
    display: grid !important;
    grid-template-columns: repeat(4, 1fr) !important;
    gap: 16px !important;
    margin-top: 22px !important;
}
.cyber-grid-item {
    background: rgba(1, 6, 16, 0.65) !important;
    border: 1px solid rgba(0, 247, 255, 0.22) !important;
    border-radius: 14px !important;
    padding: 18px 12px !important;
    text-align: center !important;
    transition: all 0.3s cubic-bezier(0.2, 0.8, 0.2, 1) !important;
}
.cyber-grid-item:hover {
    transform: translateY(-4px) !important;
    border-color: #00e5ff !important;
    box-shadow: 0 0 25px rgba(0, 229, 255, 0.35) !important;
}
.cyber-grid-label {
    color: #80deea !important;
    font-family: 'Share Tech Mono', monospace !important;
    font-size: 0.82rem !important;
    text-transform: uppercase !important;
    letter-spacing: 1px !important;
    margin-bottom: 6px !important;
}
.cyber-grid-value {
    color: #ffffff !important;
    font-size: 1.2rem !important;
    font-weight: 700 !important;
    text-shadow: 0 0 8px rgba(255,255,255,0.3) !important;
}

/* ===== K3 CONTAINER DENGAN GLASS-NEON SHADOW MATRIKS ===== */
.matrix-k3-card {
    border-radius: 18px !important;
    padding: 24px !important;
    min-height: 165px !important;
    backdrop-filter: blur(15px) !important;
    -webkit-backdrop-filter: blur(15px) !important;
    border: 1px solid rgba(255, 255, 255, 0.1) !important;
    transition: all 0.3s cubic-bezier(0.2, 0.8, 0.2, 1) !important;
}
.matrix-k3-card:hover {
    transform: translateY(-4px) !important;
}

.matrix-bahaya { 
    background: rgba(255, 23, 68, 0.09) !important; 
    border-color: rgba(255, 23, 68, 0.45) !important; 
}
.matrix-bahaya:hover { box-shadow: 0 0 30px rgba(255, 23, 68, 0.4) !important; border-color: #ff1744 !important; }

.matrix-penanganan { 
    background: rgba(0, 230, 118, 0.09) !important; 
    border-color: rgba(0, 230, 118, 0.45) !important; 
}
.matrix-penanganan:hover { box-shadow: 0 0 30px rgba(0, 230, 118, 0.4) !important; border-color: #00e676 !important; }

.matrix-penyimpanan { 
    background: rgba(213, 0, 249, 0.09) !important; 
    border-color: rgba(213, 0, 249, 0.45) !important; 
}
.matrix-penyimpanan:hover { box-shadow: 0 0 30px rgba(213, 0, 249, 0.4) !important; border-color: #d500f9 !important; }

.matrix-pembuangan { 
    background: rgba(255, 234, 0, 0.07) !important; 
    border-color: rgba(255, 234, 0, 0.45) !important; 
}
.matrix-pembuangan:hover { box-shadow: 0 0 30px rgba(255, 234, 0, 0.4) !important; border-color: #ffea00 !important; }

.matrix-k3-title {
    font-family: 'Orbitron', sans-serif !important;
    font-size: 1.15rem !important;
    font-weight: 700 !important;
    margin-bottom: 12px !important;
}
.matrix-k3-desc {
    font-size: 0.95rem !important;
    line-height: 1.65 !important;
    color: #e0f2f1 !important;
}

/* MEMBERSIHKAN DEFAULT HEADER/FOOTER BAWAAN STREAMLIT */
div[data-testid="stToolbar"], footer, header, [data-testid="stHeader"] {
    visibility: hidden !important;
    height: 0px !important;
    padding: 0px !important;
}
</style>
""", unsafe_allow_html=True)

# ==============================================================================
# 3. STATIC FILE PARSER ENGINE (OFFLINE BASE64 BUFFERING)
# ==============================================================================
current_dir = os.path.dirname(os.path.abspath(__file__))

def convert_img_to_base64(file_name):
    target_path = os.path.join(current_dir, file_name)
    if os.path.exists(target_path):
        with open(target_path, "rb") as image_file:
            return base64.b64encode(image_file.read()).decode()
    return ""

# Penarikan data biner gambar lokal milik Royyan
bytes_fsad = convert_img_to_base64("logo_fsad.jpg")
bytes_kimia = convert_img_to_base64("logo_kimia.png")
url_its_global = "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRf5tBFu4Twjqr2Sa7yV36rI-55rLKGXIULqw&s"

tag_fsad = f"<img src='data:image/jpeg;base64,{bytes_fsad}' class='img-fsad'>" if bytes_fsad else "<span style='color:#00ffff; font-family:monospace;'>[ FSAD ITS ]</span>"
tag_kimia = f"<img src='data:image/png;base64,{bytes_kimia}' class='img-kimia'>" if bytes_kimia else "<span style='color:#00ffff; font-family:monospace;'>[ DEPARTEMEN KIMIA ]</span>"

# ==============================================================================
# 4. EXECUTING VISUAL HOLOGRAPHIC BANNER PANEL
# ==============================================================================
st.markdown(f"""
<div class="cyber-header-panel">
    <div class="hologram-logo-center">
        <img src="{url_its_global}" class="img-its">
        {tag_fsad}
        {tag_kimia}
    </div>
    <div class="main-title-core"> Chemsafe <br>Pusat Data MSDS Bahan<br>Praktikum Kimia Kualitatif dan Volumetri Gravimetri</div>
    <div class="subtitle-core">MAIN_CORE_SYSTEM // DEPARTEMEN KIMIA ITS</div>
</div>
""", unsafe_allow_html=True)

# ==============================================================================
# 5. EXECUTING TERMINAL SEARCH INPUT SECTION
# ==============================================================================
st.markdown("""
<div class="search-container-glass">
    <h4 style="margin:0; color:#00e5ff; font-family:'Orbitron', sans-serif; font-size:1.1rem; letter-spacing:1px;">
        🔎 CORE INTERFACE // CARI SENYAWA / KATION-ANION
    </h4>
</div>
""", unsafe_allow_html=True)

# Pembagian kolom rasio lebar penuh (Wide Layout Mode)
search_col1, search_col2 = st.columns([5, 1])
with search_col1:
    query = st.text_input("Query Field", placeholder="Masukkan nama kation, anion, atau senyawa reagen (Contoh: Perak, Sulfat, Asam Sulfat, Nessler)...", label_visibility="collapsed")
with search_col2:
    btn_cari = st.button("EXECUTE", use_container_width=True)

# ==============================================================================
# 6. PROCESSING QUERY ENGINE FROM DATABASE FILE MATRIX
# ==============================================================================
csv_path = os.path.join(current_dir, "chemicals.csv")

if btn_cari or query:
    if query:
        if os.path.exists(csv_path):
            df = pd.read_csv(csv_path, encoding='utf-8')
            df.columns = df.columns.str.strip()
            
            for col in df.columns:
                df[col] = df[col].astype(str).str.strip()
                
            search_keyword = query.strip().lower()
            result = df[df["Chemical"].str.lower().str.contains(search_keyword, na=False)]
            
            if not result.empty:
                st.markdown(f"""
                    <div class="found-notification">
                        ⚡ SYSTEM_MAINFRAME // Found {len(result)} matching records inside mainframe matrix for '{query}'
                    </div>
                """, unsafe_allow_html=True)
                
                for idx, row in result.iterrows():
                    # --- CONTAINER 1: SPESIFIKASI FISIKA & MOLEKUL KACA GLOW ---
                    st.markdown(f"""
                        <div class="mainframe-data-wrapper">
                            <div style="font-size: 1.35rem; font-family:'Orbitron', sans-serif; font-weight: 900; color: #00e5ff; letter-spacing:1px;">
                                🧪 LEMBAR DATA REAGEN: {row['Chemical'].upper()}
                            </div>
                            <div class="cyber-grid-layout">
                                <div class="cyber-grid-item">
                                    <div class="cyber-grid-label">🧬 Rumus Kimia</div>
                                    <div class="cyber-grid-value" style="color: #00e5ff;">{row['Formula']}</div>
                                </div>
                                <div class="cyber-grid-item">
                                    <div class="cyber-grid-label">⚠️ Klasifikasi</div>
                                    <div class="cyber-grid-value" style="color: #ffea00; font-size:0.95rem;">{row['Classification']}</div>
                                </div>
                                <div class="cyber-grid-item">
                                    <div class="cyber-grid-label">⚛️ Berat Molekul ($M_r$)</div>
                                    <div class="cyber-grid-value">{row['Mr']}</div>
                                </div>
                                <div class="cyber-grid-item">
                                    <div class="cyber-grid-label">💎 Densitas</div>
                                    <div class="cyber-grid-value">{row['Density']}</div>
                                </div>
                            </div>
                        </div>
                    """, unsafe_allow_html=True)
                    
                    # --- CONTAINER 2: MATRIX DATA K3 BARIS BARU ---
                    k3_col1, k3_col2 = st.columns(2)
                    with k3_col1:
                        st.markdown(f"""
                            <div class="matrix-k3-card matrix-bahaya">
                                <div class="matrix-k3-title" style="color: #ff1744;">🚨 RISIKO & BAHAYA UTAMA:</div>
                                <div class="matrix-k3-desc">{row['Hazard']}</div>
                            </div>
                        """, unsafe_allow_html=True)
                    with k3_col2:
                        st.markdown(f"""
                            <div class="matrix-k3-card matrix-penanganan">
                                <div class="matrix-k3-title" style="color: #00e676;">🥽 CARA PENANGANAN UTAMA:</div>
                                <div class="matrix-k3-desc">{row['Handling']}</div>
                            </div>
                        """, unsafe_allow_html=True)
                        
                    # --- CONTAINER 3: MATRIX DATA K3 BARIS KEDUA ---
                    k3_col3, k3_col4 = st.columns(2)
                    
                    storage_text = row['Storage'] if ('Storage' in df.columns and row['Storage'] != 'nan') else "Simpan di dalam lemari asam berventilasi khusus, sejuk, terisolasi, dan anti-korosif."
                    disposal_text = row['Disposal'] if ('Disposal' in df.columns and row['Disposal'] != 'nan') else "Kumpulkan sisa cairan ke dalam jeriken penampungan khusus kelompok limbah logam berat laboratorium."
                    
                    with k3_col3:
                        st.markdown(f"""
                            <div class="matrix-k3-card matrix-penyimpanan">
                                <div class="matrix-k3-title" style="color: #d500f9;">📦 PROTOKOL PENYIMPANAN:</div>
                                <div class="matrix-k3-desc">{storage_text}</div>
                            </div>
                        """, unsafe_allow_html=True)
                    with k3_col4:
                        st.markdown(f"""
                            <div class="matrix-k3-card matrix-pembuangan">
                                <div class="matrix-k3-title" style="color: #ffea00;">🗑️ TATA CARA PEMBUANGAN:</div>
                                <div class="matrix-k3-desc">{disposal_text}</div>
                            </div>
                        """, unsafe_allow_html=True)
                    
                    st.markdown("<br><hr style='border:0px; border-top:1px solid rgba(0,247,255,0.15);'><br>", unsafe_allow_html=True)
            else:
                st.error(f"❌ DATABASE ERROR: Record data for '{query}' could not be identified inside mainframe memory matrix.")
        else:
            st.error("❌ CRITICAL MAIN ENGINE ERROR: Core file 'chemicals.csv' is completely missing from current folder path.")
    else:
        st.warning("⚠️ PROMPT SYSTEM: Field query is vacant. Please input chemical keywords to begin decryption.")

# ==============================================================================
# 7. CYBER FOOTER INTERFACE
# ==============================================================================
st.write("")
st.markdown("<p style='text-align: center; font-size: 0.82rem; font-family:\'Share Tech Mono\', monospace !important; color: #00e5ff; opacity: 0.55; margin-top: 40px;'>ANALYTICAL SCIENCE & CHEMICAL INSTRUMENTATION CONTROL MAIN FRAME • ITS 2026</p>", unsafe_allow_html=True)

