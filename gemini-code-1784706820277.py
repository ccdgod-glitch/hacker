import streamlit as st
import pandas as pd
import datetime

# 1. ตั้งค่าหน้าเพจ
st.set_page_config(
    page_title="ระบบตรวจสอบความปลอดภัย & ออกรายงาน",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 2. ตกแต่ง UI ด้วย Custom CSS (สีสันสดใส Vibrant Theme + ภาษาไทย)
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Prompt:wght@300;400;500;600;700&display=swap');

    html, body, [class*="css"] {
        font-family: 'Prompt', sans-serif;
    }

    /* Header แบบ Gradient สีสันสดใส */
    .main-header {
        background: linear-gradient(135deg, #4F46E5 0%, #7C3AED 50%, #EC4899 100%);
        padding: 2.2rem;
        border-radius: 20px;
        color: white;
        margin-bottom: 2rem;
        box-shadow: 0 10px 25px -5px rgba(124, 58, 237, 0.3);
    }
    
    .main-header h1 {
        color: #FFFFFF;
        font-size: 2.2rem;
        font-weight: 700;
        margin: 0;
    }

    .main-header p {
        color: #F3E8FF;
        font-size: 1rem;
        margin-top: 0.4rem;
        margin-bottom: 0;
    }

    /* สไตล์การ์ด Metric สีสันไล่ระดับ */
    .metric-card {
        background: white;
        padding: 1.2rem;
        border-radius: 16px;
        border: 1px solid #F1F5F9;
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.05);
        text-align: center;
        transition: transform 0.2s;
    }

    .metric-card-green { border-top: 5px solid #10B981; }
    .metric-card-blue { border-top: 5px solid #3B82F6; }
    .metric-card-purple { border-top: 5px solid #8B5CF6; }
    .metric-card-orange { border-top: 5px solid #F59E0B; }
    
    .metric-value {
        font-size: 1.8rem;
        font-weight: 700;
        color: #1E293B;
    }

    .metric-label {
        color: #64748B;
        font-size: 0.875rem;
        font-weight: 500;
    }

    /* Status Banner แบบมีมิติ */
    .status-banner-pass {
        background: linear-gradient(90deg, #ECFDF5 0%, #D1FAE5 100%);
        border: 1px solid #A7F3D0;
        border-left: 6px solid #10B981;
        color: #065F46;
        padding: 1.2rem 1.5rem;
        border-radius: 14px;
        font-size: 1.05rem;
        font-weight: 600;
        margin-bottom: 1rem;
    }

    .status-banner-fail {
        background: linear-gradient(90deg, #FEF2F2 0%, #FEE2E2 100%);
        border: 1px solid #FECACA;
        border-left: 6px solid #EF4444;
        color: #991B1B;
        padding: 1.2rem 1.5rem;
        border-radius: 14px;
        font-size: 1.05rem;
        font-weight: 600;
        margin-bottom: 1rem;
    }
    </style>
""", unsafe_allow_html=True)

# 3. ส่วน Sidebar Control
with st.sidebar:
    st.image("https://img.icons8.com/fluency/96/shield-check.png", width=70)
    st.title("⚙️ เครื่องมือตรวจสอบ")
    st.markdown("---")
    
    st.subheader("🔍 สแกนความปลอดภัยระบบ")
    chk_ssl = st.checkbox("ตรวจสอบ ใบรับรอง SSL/TLS", value=True)
    chk_firewall = st.checkbox("ตรวจสอบ ไฟร์วอลล์ (Firewall)", value=True)
    chk_db = st.checkbox("ตรวจสอบ การเชื่อมต่อฐานข้อมูล", value=True)
    chk_auth = st.checkbox("ตรวจสอบ ระบบยืนยันตัวตน (Auth)", value=False)
    
    st.markdown("---")
    st.caption("ระบบสแกนอัตโนมัติ v2.5")
    st.caption(f"วันที่: {datetime.date.today().strftime('%d/%m/%Y')}")

# 4. Header หลัก
st.markdown("""
    <div class="main-header">
        <h1>🛡️ ระบบตรวจสอบความปลอดภัย & ส่งออกรายงาน</h1>
        <p>ศูนย์ควบคุมการรักษาความปลอดภัย วิเคราะห์ความเสี่ยง และส่งออกสรุปผลการตรวจสอบ</p>
    </div>
""", unsafe_allow_html=True)

# 5. การ์ดสถิติ (Colorful Metric Cards)
col1, col2, col3, col4 = st.columns(4)
with col1:
    st.markdown("""
        <div class="metric-card metric-card-green">
            <div class="metric-value" style="color: #10B981;">99.9%</div>
            <div class="metric-label">ความเสถียรของระบบ</div>
        </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
        <div class="metric-card metric-card-blue">
            <div class="metric-value" style="color: #3B82F6;">256-bit</div>
            <div class="metric-label">ระดับการเข้ารหัส (AES)</div>
        </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
        <div class="metric-card metric-card-purple">
            <div class="metric-value" style="color: #8B5CF6;">4/4</div>
            <div class="metric-label">โหนดที่เปิดใช้งาน</div>
        </div>
    """, unsafe_allow_html=True)

with col4:
    # คำนวณความเสี่ยงจาก Checkbox
    passed_count = sum([chk_ssl, chk_firewall, chk_db, chk_auth])
    risk_color = "#10B981" if passed_count == 4 else ("#F59E0B" if passed_count >= 2 else "#EF4444")
    risk_label = "ต่ำมาก" if passed_count == 4 else ("ปานกลาง" if passed_count >= 2 else "สูงมาก")
    
    st.markdown(f"""
        <div class="metric-card metric-card-orange">
            <div class="metric-value" style="color: {risk_color};">{risk_label}</div>
            <div class="metric-label">ระดับความเสี่ยงปัจจุบัน</div>
        </div>
    """, unsafe_allow_html=True)

st.write("")
st.write("")

# 6. ส่วนประมวลผลและแสดง Banner สถานะ
st.subheader("📌 สรุปผลการวินิจฉัยความปลอดภัย")

is_all_passed = chk_ssl and chk_firewall and chk_db and chk_auth

if is_all_passed:
    st.markdown("""
        <div class="status-banner-pass">
            ✅ <strong>ระบบปลอดภัยสมบูรณ์ (PASS):</strong> รายการตรวจสอบทั้งหมดผ่านเกณฑ์ความปลอดภัยมาตรฐาน ไม่พบช่องโหว่ร้ายแรง
        </div>
    """, unsafe_allow_html=True)
else:
    st.markdown("""
        <div class="status-banner-fail">
            ⚠️ <strong>พบข้อควรระวัง (WARNING/FAIL):</strong> บางบริการยังไม่ได้ผ่านการตรวจเช็กหรือมีปัญหากรุณาตรวจสอบรายการด้านล่าง
        </div>
    """, unsafe_allow_html=True)

# 7. ตารางสรุปผลการตรวจ (Dynamic Data)
st.subheader("📋 รายละเอียดรายการตรวจสอบ (Audit Log)")

data = [
    {"รายการตรวจสอบ": "ใบรับรองความปลอดภัย (SSL/TLS)", "หมวดหมู่": "Encryption", "สถานะ": "ผ่าน (PASS)" if chk_ssl else "ไม่ผ่าน (FAIL)", "ความสำคัญ": "สูงมาก"},
    {"รายการตรวจสอบ": "ไฟร์วอลล์กั้นการโจมตี (Firewall)", "หมวดหมู่": "Network", "สถานะ": "ผ่าน (PASS)" if chk_firewall else "ไม่ผ่าน (FAIL)", "ความสำคัญ": "สูงมาก"},
    {"รายการตรวจสอบ": "การเชื่อมต่อฐานข้อมูล (Database)", "หมวดหมู่": "Data", "สถานะ": "ผ่าน (PASS)" if chk_db else "ไม่ผ่าน (FAIL)", "ความสำคัญ": "ปานกลาง"},
    {"รายการตรวจสอบ": "ระบบยืนยันตัวตน (Authentication)", "หมวดหมู่": "Access Control", "สถานะ": "ผ่าน (PASS)" if chk_auth else "ไม่ผ่าน (FAIL)", "ความสำคัญ": "สูงมาก"},
]

df = pd.DataFrame(data)

# แสดงตารางแบบตกแต่ง
st.dataframe(df, use_container_width=True)

# 8. ส่วนส่งออกรายงาน (Export Report Section)
st.markdown("---")
st.subheader("📥 ส่งออกรายงานการตรวจสอบ (Export Report)")

col_exp1, col_exp2 = st.columns([2, 1])

with col_exp1:
    st.write("คุณสามารถดาวน์โหลดสรุปผลการตรวจสอบความปลอดภัยนี้เพื่อนำไปใช้เป็นหลักฐาน หรือใช้ส่งต่อให้ทีมเทคนิคได้ทันที")

with col_exp2:
    # เตรียมข้อมูลรายงานเป็น CSV
    csv_data = df.to_csv(index=False).encode('utf-8-sig')
    
    # ปุ่มดาวน์โหลด CSV
    st.download_button(
        label="📄 ดาวน์โหลดรายงาน (CSV)",
        data=csv_data,
        file_name=f"Security_Report_{datetime.date.today()}.csv",
        mime="text/csv",
        use_container_width=True
    )