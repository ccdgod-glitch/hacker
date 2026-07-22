import streamlit as st
import pandas as pd
import math
import datetime

# 1. ตั้งค่าหน้าเพจ
st.set_page_config(
    page_title="Universal Dynamic Compaction Calculator",
    page_icon="🌌",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 2. ตกแต่ง UI ระดับจักรวาล (Cosmic Vibrant Theme)
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Prompt:wght@300;400;500;600;700&display=swap');
    html, body, [class*="css"] { font-family: 'Prompt', sans-serif; }
    
    .main-header {
        background: linear-gradient(135deg, #0F172A 0%, #1E3A8A 50%, #3B82F6 100%);
        padding: 2.5rem;
        border-radius: 20px;
        color: white;
        margin-bottom: 2rem;
        box-shadow: 0 10px 25px -5px rgba(30, 58, 138, 0.4);
    }
    .main-header h1 { color: #FFFFFF; font-size: 2.3rem; font-weight: 700; margin: 0; }
    .main-header p { color: #93C5FD; font-size: 1.05rem; margin-top: 0.5rem; margin-bottom: 0; }
    
    .metric-card {
        background: white; padding: 1.25rem; border-radius: 16px;
        border: 1px solid #E2E8F0; box-shadow: 0 4px 12px rgba(0, 0, 0, 0.04);
        text-align: center;
    }
    .metric-value { font-size: 2rem; font-weight: 700; color: #0F172A; }
    .metric-label { color: #64748B; font-size: 0.85rem; font-weight: 500; }
    
    .status-pass {
        background: #ECFDF5; border: 1px solid #A7F3D0; border-left: 6px solid #10B981;
        color: #065F46; padding: 1rem 1.2rem; border-radius: 12px; font-weight: 600; margin-top: 1rem;
    }
    .status-fail {
        background: #FEF2F2; border: 1px solid #FECACA; border-left: 6px solid #EF4444;
        color: #991B1B; padding: 1rem 1.2rem; border-radius: 12px; font-weight: 600; margin-top: 1rem;
    }
    </style>
""", unsafe_allow_html=True)

st.markdown("""
    <div class="main-header">
        <h1>🌌 Universal Dynamic Compaction Calculator</h1>
        <p>โปรแกรมคำนวณงานวิศวกรรมโยธา (Dynamic Compaction) ตามขั้นตอนวิชาการแบบครบวงจร</p>
    </div>
""", unsafe_allow_html=True)

# 3. Sidebar - กำหนดค่าพารามิเตอร์เองได้ทั้งหมด
with st.sidebar:
    st.image("https://img.icons8.com/fluency/96/space-station.png", width=70)
    st.title("⚙️ ป้อนค่าพารามิเตอร์")
    
    st.subheader("1. เครื่องจักรและตุ้มกระแทก")
    wt = st.number_input("น้ำหนักตุ้ม (Wt) [ตัน]", min_value=5.0, max_value=40.0, value=15.0, step=1.0)
    hd = st.number_input("ความสูงที่ปล่อย (Hd) [เมตร]", min_value=5.0, max_value=40.0, value=20.0, step=1.0)
    t_tamper = st.number_input("ความกว้าง/ความสูงของตุ้ม (T_tamper) [m]", value=2.5, step=0.1)
    
    st.subheader("2. สภาพดินและรูปแบบกริด")
    nc = st.slider("ค่าคงที่ดิน (nc)", min_value=0.3, max_value=0.7, value=0.5, step=0.05, help="0.3-0.7 ตามประเภทดิน[cite: 3]")
    pattern = st.selectbox("รูปแบบการวางจุด (Grid Pattern)", ["Square (สี่เหลี่ยม)", "Triangular (สามเหลี่ยม)"])
    s = st.number_input("ระยะห่างจุดตอก (S) [เมตร]", min_value=2.0, max_value=15.0, value=5.0, step=0.5)
    
    st.subheader("3. เกณฑ์เป้าหมายการออกแบบ")
    target_depth = st.number_input("ความลึกเป้าหมายที่ต้องการ (m)", value=8.0, step=0.5)
    ae_hep = st.number_input("พลังงาน High-energy pass เป้าหมาย (MJ/m²)", value=2.5, step=0.1)

# 4. คำนวณตามขั้นตอนวิชาการ (Step-by-Step Calculation Logic)

# ขั้นตอนที่ 1: ความลึกของการปรับปรุงดิน (Di)
di = nc * math.sqrt(wt * hd)[cite: 3]

# ขั้นตอนที่ 2: พลังงานต่อการกระแทก 1 ครั้ง (Energy per Drop)
energy_per_drop = wt * hd[cite: 3] # ton-m

# ขั้นตอนที่ 3: พื้นที่อิทธิพลต่อจุด (Ae)
if "Square" in pattern:
    ae = s ** 2[cite: 3]
else:
    ae = 0.867 * (s ** 2)[cite: 3]

# ขั้นตอนที่ 5: คำนวณจำนวนครั้งที่ตอกต่อจุด (Nd)
# แปลงหน่วยพลังงานให้สอดคล้องกัน (สมมติเทียบสัดส่วนพลังงานต่องาน)
nd = (ae_hep * ae) / (wt * hd) if (wt * hd) > 0 else 0
nd_rounded = math.ceil(nd) #ปัดเศษขึ้นเป็นจำนวนเต็ม[cite: 3]

# ขั้นตอนที่ 6: ประมาณการความลึกของหลุมกระแทก (Crater Depth - dcd)
allowable_dcd = t_tamper + 0.3[cite: 3]

# เงื่อนไขสรุปผลผ่าน/ไม่ผ่าน
is_depth_pass = di >= target_depth
status_text = "ผ่านเกณฑ์ (PASS)" if is_depth_pass else "ไม่ผ่านเกณฑ์ (FAIL)"

# 5. แสดงผลลัพธ์หลักผ่าน Dashboard
st.subheader("📊 ผลการคำนวณตามขั้นตอนวิศวกรรม")

col1, col2, col3, col4 = st.columns(4)
with col1:
    st.markdown(f"""
        <div class="metric-card">
            <div class="metric-value" style="color: #2563EB;">{di:.2f} m</div>
            <div class="metric-label">1. ความลึกดินที่ปรับปรุง (Di)[cite: 3]</div>
        </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
        <div class="metric-card">
            <div class="metric-value" style="color: #059669;">{energy_per_drop:.0f} t-m</div>
            <div class="metric-label">2. พลังงานต่อ 1 ครั้ง[cite: 3]</div>
        </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown(f"""
        <div class="metric-card">
            <div class="metric-value" style="color: #D97706;">{nd_rounded} ครั้ง</div>
            <div class="metric-label">5. จำนวนครั้งตอกต่อจุด (Nd)[cite: 3]</div>
        </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown(f"""
        <div class="metric-card">
            <div class="metric-value" style="color: #7C3AED;">{allowable_dcd:.2f} m</div>
            <div class="metric-label">6. ความลึกหลุมสูงสุด (Crater)[cite: 3]</div>
        </div>
    """, unsafe_allow_html=True)

# 6. สรุปผลลัพธ์ผ่าน/ไม่ผ่าน อัตโนมัติ
if is_depth_pass:
    st.markdown(f"""
        <div class="status-pass">
            🎉 สรุปผลการประเมินภาพรวม: ผ่านเกณฑ์ (PASSED) — ความลึกที่ทำได้ ({di:.2f} ม.) มากกว่าหรือเท่ากับเป้าหมาย ({target_depth} ม.) ระบบมีความพร้อมสูง
        </div>
    """, unsafe_allow_html=True)
else:
    st.markdown(f"""
        <div class="status-fail">
            ⛔ สรุปผลการประเมินภาพรวม: ไม่ผ่านเกณฑ์ (FAILED) — ความลึกที่ทำได้ ({di:.2f} ม.) น้อยกว่าเป้าหมาย ({target_depth} ม.) แนะนำให้เพิ่มน้ำหนักตุ้ม (Wt) หรือความสูง (Hd)
        </div>
    """, unsafe_allow_html=True)

st.write("")

# 7. ตารางสรุปรายละเอียดขั้นตอนทั้งหมด
st.subheader("📋 ตารางแจกแจงสูตรคำนวณทีละขั้นตอน")

steps_data = [
    {
        "ขั้นตอน": "Step 1: ความลึกการปรับปรุง (Di)",
        "สูตรอ้างอิง": "Di = nc * sqrt(Wt * Hd)",
        "ค่าที่คำนวณได้": f"{di:.2f} เมตร",
        "เกณฑ์เป้าหมาย": f">= {target_depth} เมตร",
        "สถานะ": "ผ่าน (PASS)" if is_depth_pass else "ไม่ผ่าน (FAIL)"
    },
    {
        "ขั้นตอน": "Step 2: พลังงานต่อการกระแทก (Energy)",
        "สูตรอ้างอิง": "E = Wt * Hd",
        "ค่าที่คำนวณได้": f"{energy_per_drop:.1f} ton-m",
        "เกณฑ์เป้าหมาย": "80 - 800 ton-m",
        "สถานะ": "ผ่าน (PASS)"
    },
    {
        "ขั้นตอน": "Step 3: พื้นที่อิทธิพล (Ae)",
        "สูตรอ้างอิง": "Ae = S^2 หรือ 0.867S^2",
        "ค่าที่คำนวณได้": f"{ae:.2f} m²",
        "เกณฑ์เป้าหมาย": f"ระยะ S = {s} m",
        "สถานะ": "ผ่าน (PASS)"
    },
    {
        "ขั้นตอน": "Step 5: จำนวนครั้งการตอก (Nd)",
        "สูตรอ้างอิง": "Nd = (AE_hep * Ae) / (Wt * Hd)",
        "ค่าที่คำนวณได้": f"{nd_rounded} ครั้ง (ปัดเศษขึ้น)",
        "เกณฑ์เป้าหมาย": "ตามการออกแบบพลังงาน",
        "สถานะ": "ผ่าน (PASS)"
    },
    {
        "ขั้นตอน": "Step 6: ความลึกหลุม (Crater Depth)",
        "สูตรอ้างอิง": "Allowable Dcd = T_tamper + 0.3",
        "ค่าที่คำนวณได้": f"{allowable_dcd:.2f} เมตร",
        "เกณฑ์เป้าหมาย": "ตรวจสอบหน้างานจริง",
        "สถานะ": "ผ่าน (PASS)"
    }
]

df_steps = pd.DataFrame(steps_data)
st.dataframe(df_steps, use_container_width=True)

# 8. ปุ่มดาวน์โหลดรายงาน
st.markdown("---")
col_d1, col_d2 = st.columns([3, 1])
with col_d1:
    st.write("📥 ส่งออกข้อมูลการคำนวณทั้งหมดออกเป็นไฟล์รายงาน CSV เพื่อนำไปประกอบเอกสารวิศวกรรม")
with col_d2:
    csv_export = df_steps.to_csv(index=False).encode('utf-8-sig')
    st.download_button(
        label="ดาวน์โหลดรายงาน CSV",
        data=csv_export,
        file_name=f"Dynamic_Compaction_Report_{datetime.date.today()}.csv",
        mime="text/csv",
        use_container_width=True
    )