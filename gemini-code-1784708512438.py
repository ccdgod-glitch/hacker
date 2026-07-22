import streamlit as st
import pandas as pd
import numpy as np
import math
import matplotlib.pyplot as plt
import datetime

# ---------------------------------------------------------
# 1. Page Configuration & Custom CSS (Cosmic Theme)
# ---------------------------------------------------------
st.set_page_config(
    page_title="Universal Dynamic Compaction Suite",
    page_icon="🌌",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Prompt:wght@300;400;500;600;700&display=swap');
    html, body, [class*="css"] { font-family: 'Prompt', sans-serif; }
    
    .hero-container {
        background: linear-gradient(135deg, #0f172a 0%, #1e1b4b 50%, #312e81 100%);
        padding: 2rem;
        border-radius: 20px;
        color: white;
        margin-bottom: 2rem;
        border: 1px solid rgba(255, 255, 255, 0.1);
        box-shadow: 0 10px 30px rgba(0,0,0,0.3);
    }
    .hero-title { font-size: 2.2rem; font-weight: 700; color: #ffffff; margin: 0; }
    .hero-subtitle { font-size: 1rem; color: #a5b4fc; margin-top: 0.5rem; }
    
    .metric-card {
        background: #ffffff;
        border-radius: 16px;
        padding: 1.2rem;
        border: 1px solid #e2e8f0;
        box-shadow: 0 4px 15px rgba(0,0,0,0.05);
        text-align: center;
    }
    .metric-value { font-size: 1.8rem; font-weight: 700; color: #1e293b; }
    .metric-label { font-size: 0.85rem; color: #64748b; font-weight: 500; margin-top: 0.3rem; }
    
    .pass-banner {
        background: #f0fdf4; border-left: 6px solid #22c55e;
        color: #15803d; padding: 1rem 1.2rem; border-radius: 12px; font-weight: 600;
    }
    .fail-banner {
        background: #fef2f2; border-left: 6px solid #ef4444;
        color: #b91c1c; padding: 1rem 1.2rem; border-radius: 12px; font-weight: 600;
    }
    </style>
""", unsafe_allow_html=True)

# ---------------------------------------------------------
# 2. Database Presets (อ้างอิงตารางหน้า 14 และ 16)
# ---------------------------------------------------------
SOIL_DATABASE = {
    "มวลรวมหยาบระบายน้ำดี (Granular / Coarse Aggregate)": {"nc": 0.50, "uae": 225.0}, #
    "มวลรวมละเอียดกึ่งระบายน้ำ / ดินเหนียวเหนือระดับน้ำ": {"nc": 0.40, "uae": 300.0}, #
    "ทรายปนตะกอนทรายอิ่มตัว (Silty Sand Saturated 15-35%)": {"nc": 0.65, "uae": 590.0}, #
    "พื้นที่บ่อฝังกลบขยะ (Landfill Site)": {"nc": 0.50, "uae": 850.0}, #
    "กำหนดค่าเอง (Custom Configuration)": {"nc": 0.50, "uae": 300.0}
}

# ---------------------------------------------------------
# 3. Sidebar UI - Parameter Inputs
# ---------------------------------------------------------
with st.sidebar:
    st.markdown("## ⚙️ ตั้งค่าการคำนวณ")
    
    st.subheader("1. สภาพดิน (Soil Profile)")
    soil_choice = st.selectbox("เลือกประเภทดินตามมาตรฐาน", list(SOIL_DATABASE.keys()))
    
    if soil_choice == "กำหนดค่าเอง (Custom Configuration)":
        nc_val = st.slider("ค่าคงที่ดิน (nc)", 0.30, 0.70, 0.50, 0.05, help="อ้างอิงช่วง 0.3 - 0.7") #
        uae_val = st.number_input("พลังงานต่อความลึก UAE (kJ/m³)", value=300.0, step=50.0) #
    else:
        nc_val = SOIL_DATABASE[soil_choice]["nc"]
        uae_val = SOIL_DATABASE[soil_choice]["uae"]
        st.info(f"📌 ค่าที่เลือกอัตโนมัติ:\n- nc = {nc_val}\n- UAE = {uae_val:.0f} kJ/m³") #
        
    target_depth = st.number_input("🎯 ความลึกเป้าหมายที่ต้องการปรับปรุง (m)", value=8.0, step=0.5)
    
    st.markdown("---")
    st.subheader("2. เครื่องจักร & ตุ้มกระแทก")
    wt = st.number_input("น้ำหนักตุ้ม Wt (ton)", min_value=5.0, max_value=40.0, value=15.0, step=1.0) #
    hd = st.number_input("ความสูงปล่อยตกลงมา Hd (m)", min_value=5.0, max_value=40.0, value=20.0, step=1.0) #
    tamper_d = st.number_input("เส้นผ่านศูนย์กลาง/ขนาดตุ้ม D (m)", value=2.0, step=0.1) #
    tamper_h = st.number_input("ความสูงของตัวตุ้ม T_tamper (m)", value=1.5, step=0.1) #
    
    st.markdown("---")
    st.subheader("3. การผังจุดตอก (Grid Pattern)")
    pattern = st.radio("รูปแบบผังกริด", ["Square Pattern (สี่เหลี่ยม)", "Triangular Pattern (สามเหลี่ยม)"]) #
    s_factor = st.slider("อัตราส่วนระยะห่าง (S / Tamper Dia)", 1.5, 2.5, 2.0, 0.1, help="ค่าแนะนำ 1.5 - 2.5 เท่า") #
    spacing_s = s_factor * tamper_d #
    st.caption(f"ระยะห่างระหว่างจุดตอก (S) = **{spacing_s:.2f} เมตร**")

# ---------------------------------------------------------
# 4. Core Calculations (6-Step Academic Logic)
# ---------------------------------------------------------
# Step 1: Depth of Improvement (Di)
di = nc_val * math.sqrt(wt * hd) #

# Step 2: Energy per Drop (E)
energy_drop = wt * hd # ton-m #
energy_drop_knm = energy_drop * 9.81 # kN-m

# Step 3: Influence Area (Ae)
if "Square" in pattern:
    ae = spacing_s ** 2 #
else:
    ae = 0.867 * (spacing_s ** 2) #

# Step 4: Total & High Energy Pass Energy
# AE_total = UAE * Di (MJ/m²)
ae_total_mj = (uae_val * di) / 1000.0 #
# สมมติสัดส่วน High-Energy Pass เป็น 80% ของพลังงานรวม
ae_hep_mj = ae_total_mj * 0.8 #

# Step 5: Number of Drops per Point (Nd)
# Wt * Hd ในหน่วย MJ = (wt * hd * 9.81) / 1000
energy_drop_mj = (wt * hd * 9.81) / 1000.0
nd = (ae_hep_mj * ae) / energy_drop_mj if energy_drop_mj > 0 else 0 #
nd_rounded = math.ceil(nd) #

# Step 6: Allowable Crater Depth
allowable_dcd = tamper_h + 0.3 #

# Evaluation Check
is_depth_pass = di >= target_depth

# ---------------------------------------------------------
# 5. Main Dashboard Render
# ---------------------------------------------------------
st.markdown("""
    <div class="hero-container">
        <div class="hero-title">🌌 Universal Dynamic Compaction Suite</div>
        <div class="hero-subtitle">ระบบคำนวณและจำลองการบดอัดดินแบบพลวัตระดับวิศวกรรมอาชีพ</div>
    </div>
""", unsafe_allow_html=True)

# PASS/FAIL Banner
if is_depth_pass:
    st.markdown(f"""
        <div class="pass-banner">
            ✅ <b>สรุปผลการประเมิน: ผ่านเกณฑ์ (PASSED)</b><br>
            ความลึกการปรับปรุงดินที่ทำได้ ({di:.2f} ม.) สูงกว่าความลึกเป้าหมาย ({target_depth:.2f} ม.)
        </div>
    """, unsafe_allow_html=True)
else:
    st.markdown(f"""
        <div class="fail-banner">
            ❌ <b>สรุปผลการประเมิน: ไม่ผ่านเกณฑ์ (FAILED)</b><br>
            ความลึกที่ทำได้ ({di:.2f} ม.) ยังน้อยกว่าเป้าหมาย ({target_depth:.2f} ม.) แนะนำให้เพิ่ม Wt หรือ Hd
        </div>
    """, unsafe_allow_html=True)

st.write("")

# Metrics Row
col1, col2, col3, col4 = st.columns(4)
with col1:
    st.markdown(f"""
        <div class="metric-card">
            <div class="metric-value" style="color:#2563eb;">{di:.2f} m</div>
            <div class="metric-label">1. ความลึกการปรับปรุง (Di)</div>
        </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
        <div class="metric-card">
            <div class="metric-value" style="color:#059669;">{energy_drop:.0f} t-m</div>
            <div class="metric-label">2. พลังงานต่อการตก 1 ครั้ง</div>
        </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown(f"""
        <div class="metric-card">
            <div class="metric-value" style="color:#d97706;">{nd_rounded} ครั้ง</div>
            <div class="metric-label">5. จำนวนการตกต่อจุด (Nd)</div>
        </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown(f"""
        <div class="metric-card">
            <div class="metric-value" style="color:#7c3aed;">{allowable_dcd:.2f} m</div>
            <div class="metric-label">6. ความลึกหลุมยอมให้ (Crater)</div>
        </div>
    """, unsafe_allow_html=True)

st.markdown("---")

# ---------------------------------------------------------
# 6. Interactive Tabs
# ---------------------------------------------------------
tab1, tab2, tab3 = st.tabs(["🗺️ ผังจำลองจุดตอก (2D Visualizer)", "📋 รายละเอียดการคำนวณ 6 ขั้นตอน", "📥 ส่งออกรายงาน"])

# --- TAB 1: 2D Grid Visualizer ---
with tab1:
    st.subheader("ผังจำลองกริดการตอกกระแทก (Drop Grid Visualizer)")
    st.caption("แสดงตำแหน่งจุดตอกและขนาดเส้นผ่านศูนย์กลางของตุ้มกระแทกตามมาตราส่วนจริง")
    
    fig, ax = plt.subplots(figsize=(8, 6))
    grid_size = 4
    
    x_coords, y_coords = [], []
    for i in range(grid_size):
        for j in range(grid_size):
            if "Triangular" in pattern and i % 2 != 0:
                x = j * spacing_s + (spacing_s / 2.0)
            else:
                x = j * spacing_s
            y = i * spacing_s * (0.866 if "Triangular" in pattern else 1.0)
            x_coords.append(x)
            y_coords.append(y)
            
            # วาดวงกลมแสดงขนาดตุ้ม
            circle = plt.Circle((x, y), tamper_d / 2.0, color='#3b82f6', alpha=0.3)
            ax.add_patch(circle)

    ax.scatter(x_coords, y_coords, color='#1e3a8a', s=50, zorder=5, label="จุดศูนย์กลางการตอก")
    ax.set_aspect('equal')
    ax.set_xlabel("ระยะทิศทาง X (เมตร)")
    ax.set_ylabel("ระยะทิศทาง Y (เมตร)")
    ax.set_title(f"จำลองการวางจุดตอกแบบ {pattern} (S = {spacing_s:.2f} m)")
    ax.grid(True, linestyle='--', alpha=0.5)
    ax.legend(loc='upper right')
    
    st.pyplot(fig)

# --- TAB 2: Detailed Table ---
with tab2:
    st.subheader("ตารางแจกแจงรายการคำนวณอย่างละเอียด")
    
    details = [
        {"ขั้นตอน": "1. ความลึกการปรับปรุง (Di)", "สมการ": "Di = nc * sqrt(Wt * Hd)", "ค่าคำนวณ": f"{di:.2f} m", "หมายเหตุ": f"เป้าหมาย >= {target_depth} m"}, #
        {"ขั้นตอน": "2. พลังงานกระแทกต่อครั้ง (E)", "สมการ": "E = Wt * Hd", "ค่าคำนวณ": f"{energy_drop:.1f} ton-m ({energy_drop_knm:.0f} kN-m)", "หมายเหตุ": "เกณฑ์ทั่วไป 80 - 800 ton-m"}, #
        {"ขั้นตอน": "3. พื้นที่อิทธิพล (Ae)", "สมการ": "Ae = S² หรือ 0.867S²", "ค่าคำนวณ": f"{ae:.2f} m²", "หมายเหตุ": f"ระยะ S = {spacing_s:.2f} m"}, #
        {"ขั้นตอน": "4. พลังงานรวมที่ใช้ (AE_total)", "สมการ": "AE_total = UAE * Di", "ค่าคำนวณ": f"{ae_total_mj:.2f} MJ/m²", "หมายเหตุ": f"UAE = {uae_val} kJ/m³"}, #
        {"ขั้นตอน": "5. จำนวนครั้งตอกต่อจุด (Nd)", "สมการ": "Nd = (AE_HEP * Ae) / (Wt * Hd)", "ค่าคำนวณ": f"{nd_rounded} ครั้ง/จุด", "หมายเหตุ": f"คำนวณจริง = {nd:.2f} ปัดเศษขึ้น"}, #
        {"ขั้นตอน": "6. ความลึกหลุมกระแทก (Crater)", "สมการ": "Allowable Dcd = T_tamper + 0.3", "ค่าคำนวณ": f"{allowable_dcd:.2f} m", "หมายเหตุ": "วัดจริงหน้างานไม่ควรเกินค่านี่"} #
    ]
    st.table(pd.DataFrame(details))

# --- TAB 3: Export Report ---
with tab3:
    st.subheader("ดาวน์โหลดรายงานการคำนวณ")
    st.write("สามารถส่งออกข้อมูลเพื่อนำไปทำรายการคำนวณประกอบแบบวิศวกรรมโยธา")
    
    report_df = pd.DataFrame(details)
    csv_data = report_df.to_csv(index=False).encode('utf-8-sig')
    
    st.download_button(
        label="📄 ดาวน์โหลดรายงานสรุป (CSV File)",
        data=csv_data,
        file_name=f"Dynamic_Compaction_Calculation_{datetime.date.today()}.csv",
        mime="text/csv",
        use_container_width=True
    )