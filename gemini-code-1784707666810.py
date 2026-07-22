import streamlit as st
import pandas as pd
import math
import datetime

# 1. ตั้งค่าหน้าเพจ
st.set_page_config(
    page_title="Dynamic Compaction Calculator",
    page_icon="🏗️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 2. ตกแต่ง UI ด้วย Custom CSS
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Prompt:wght@300;400;500;600;700&display=swap');
    html, body, [class*="css"] { font-family: 'Prompt', sans-serif; }
    
    .main-header {
        background: linear-gradient(135deg, #F97316 0%, #EA580C 50%, #9A3412 100%);
        padding: 2.2rem;
        border-radius: 20px;
        color: white;
        margin-bottom: 2rem;
        box-shadow: 0 10px 25px -5px rgba(234, 88, 12, 0.3);
    }
    .main-header h1 { color: #FFFFFF; font-size: 2.2rem; font-weight: 700; margin: 0; }
    .main-header p { color: #FFEDD5; font-size: 1rem; margin-top: 0.4rem; margin-bottom: 0; }
    
    .metric-card {
        background: white; padding: 1.25rem; border-radius: 16px;
        border: 1px solid #E2E8F0; box-shadow: 0 4px 12px rgba(0, 0, 0, 0.03);
        text-align: center;
    }
    .metric-value { font-size: 2.2rem; font-weight: 700; color: #0F172A; }
    .metric-label { color: #64748B; font-size: 0.9rem; font-weight: 500; }
    </style>
""", unsafe_allow_html=True)

st.markdown("""
    <div class="main-header">
        <h1>🏗️ Dynamic Compaction Design & Calculator</h1>
        <p>โปรแกรมคำนวณพารามิเตอร์การบดอัดดินแบบพลวัต สำหรับวิศวกรรมปฐพีกลศาสตร์</p>
    </div>
""", unsafe_allow_html=True)

# 3. Sidebar รับค่าพารามิเตอร์ (Input Parameters)
with st.sidebar:
    st.image("https://img.icons8.com/fluency/96/crane.png", width=70)
    st.title("⚙️ ป้อนข้อมูลหน้างาน")
    
    st.subheader("1. ข้อมูลปั้นจั่นและตุ้มน้ำหนัก")
    weight = st.number_input("น้ำหนักตุ้ม (W) [ตัน]", min_value=5.0, max_value=50.0, value=15.0, step=1.0)
    height = st.number_input("ความสูงที่ปล่อย (H) [เมตร]", min_value=5.0, max_value=40.0, value=20.0, step=1.0)
    blows = st.number_input("จำนวนครั้งที่ตอกต่อจุด (N)", min_value=1, max_value=20, value=10, step=1)
    
    st.subheader("2. ข้อมูลสภาพดินและระยะกริด")
    soil_factor = st.slider("ค่าสัมประสิทธิ์ดิน (n)", min_value=0.3, max_value=0.8, value=0.5, step=0.05, 
                            help="0.5 สำหรับดินทรายทั่วไป, 0.3 สำหรับดินเม็ดละเอียด")
    grid_spacing = st.number_input("ระยะห่างจุดตอก (S) [เมตร]", min_value=2.0, max_value=15.0, value=5.0, step=0.5)
    
    target_energy = st.number_input("พลังงานเป้าหมายที่ต้องการ (ton-m/m²)", value=250)

# 4. การคำนวณ (Calculations)
influence_depth = soil_factor * math.sqrt(weight * height)
area_per_point = grid_spacing ** 2
applied_energy = (blows * weight * height) / area_per_point
energy_status = "ผ่านเกณฑ์ (PASS)" if applied_energy >= target_energy else "ไม่ผ่านเกณฑ์ (FAIL)"
energy_color = "#10B981" if applied_energy >= target_energy else "#EF4444"

# 5. แสดงผลลัพธ์ (Metrics)
st.subheader("📊 ผลการคำนวณทางวิศวกรรม (Engineering Outputs)")

col1, col2, col3, col4 = st.columns(4)
with col1:
    st.markdown(f"""
        <div class="metric-card" style="border-top: 5px solid #3B82F6;">
            <div class="metric-value">{influence_depth:.2f} m</div>
            <div class="metric-label">ความลึกที่ปรับปรุงได้ (D)</div>
        </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
        <div class="metric-card" style="border-top: 5px solid {energy_color};">
            <div class="metric-value" style="color: {energy_color};">{applied_energy:.1f}</div>
            <div class="metric-label">พลังงานที่กระทำ (ton-m/m²)</div>
        </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown(f"""
        <div class="metric-card" style="border-top: 5px solid #F59E0B;">
            <div class="metric-value">{area_per_point:.2f} m²</div>
            <div class="metric-label">พื้นที่รับอิทธิพลต่อ 1 จุด (A)</div>
        </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown(f"""
        <div class="metric-card" style="border-top: 5px solid #8B5CF6;">
            <div class="metric-value">{weight * height:.0f}</div>
            <div class="metric-label">พลังงานจลน์ต่อการตอก 1 ครั้ง</div>
        </div>
    """, unsafe_allow_html=True)

st.write("")

# 6. สรุปผลและตารางรายงาน
st.subheader("📋 สรุปความสอดคล้องกับข้อกำหนด (Specification Check)")

results_data = {
    "พารามิเตอร์": ["ความลึกอิทธิพล (Depth of Influence)", "พลังงานรวมต่อพื้นที่ (Applied Energy)"],
    "สัญลักษณ์": ["D", "E"],
    "ค่าที่คำนวณได้": [f"{influence_depth:.2f} เมตร", f"{applied_energy:.2f} ton-m/m²"],
    "เกณฑ์เป้าหมาย": ["-", f">= {target_energy} ton-m/m²"],
    "สถานะ": ["-", energy_status]
}
df_results = pd.DataFrame(results_data)
st.dataframe(df_results, use_container_width=True)

st.info("💡 **คำแนะนำเพิ่มเติม:** หากพลังงานที่กระทำ (Applied Energy) ต่ำกว่าเกณฑ์เป้าหมาย แนะนำให้เพิ่มจำนวนครั้งการตอก (N) หรือลดระยะห่างจุดตอก (S)")

# 7. ดาวน์โหลดรายงาน
csv = df_results.to_csv(index=False).encode('utf-8-sig')
st.download_button(
    label="📥 ดาวน์โหลดรายงานการคำนวณ (CSV)",
    data=csv,
    file_name=f"Dynamic_Compaction_Calc_{datetime.date.today()}.csv",
    mime="text/csv",
    use_container_width=True
)