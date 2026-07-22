import streamlit as st
import pandas as pd
import datetime

# 1. ตั้งค่าหน้าเพจ
st.set_page_config(
    page_title="ระบบกำหนดเกณฑ์ & สรุปผลการตรวจสอบ",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 2. ตกแต่ง UI ด้วย Custom CSS (สีสันสดใส Vibrant Gradient Theme)
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Prompt:wght@300;400;500;600;700&display=swap');

    html, body, [class*="css"] {
        font-family: 'Prompt', sans-serif;
    }

    /* Header แบบ Gradient สีสันสดใส */
    .main-header {
        background: linear-gradient(135deg, #0284C7 0%, #2563EB 50%, #7C3AED 100%);
        padding: 2.2rem;
        border-radius: 20px;
        color: white;
        margin-bottom: 2rem;
        box-shadow: 0 10px 25px -5px rgba(37, 99, 235, 0.3);
    }
    
    .main-header h1 {
        color: #FFFFFF;
        font-size: 2.2rem;
        font-weight: 700;
        margin: 0;
    }

    .main-header p {
        color: #E0F2FE;
        font-size: 1rem;
        margin-top: 0.4rem;
        margin-bottom: 0;
    }

    /* สไตล์การ์ด Metric */
    .metric-card {
        background: white;
        padding: 1.25rem;
        border-radius: 16px;
        border: 1px solid #E2E8F0;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.03);
        text-align: center;
    }
    
    .metric-value {
        font-size: 2rem;
        font-weight: 700;
        color: #0F172A;
    }

    .metric-label {
        color: #64748B;
        font-size: 0.875rem;
        font-weight: 500;
    }

    /* Banner สถานะสรุปผล */
    .status-banner-pass {
        background: linear-gradient(90deg, #ECFDF5 0%, #D1FAE5 100%);
        border: 1px solid #A7F3D0;
        border-left: 6px solid #10B981;
        color: #065F46;
        padding: 1.2rem 1.5rem;
        border-radius: 14px;
        font-size: 1.1rem;
        font-weight: 600;
        margin-bottom: 1.5rem;
    }

    .status-banner-fail {
        background: linear-gradient(90deg, #FEF2F2 0%, #FEE2E2 100%);
        border: 1px solid #FECACA;
        border-left: 6px solid #EF4444;
        color: #991B1B;
        padding: 1.2rem 1.5rem;
        border-radius: 14px;
        font-size: 1.1rem;
        font-weight: 600;
        margin-bottom: 1.5rem;
    }
    </style>
""", unsafe_allow_html=True)

# 3. Header หลัก
st.markdown("""
    <div class="main-header">
        <h1>🎯 ระบบกำหนดเกณฑ์การประเมิน & สรุปผลการตรวจสอบ</h1>
        <p>กำหนดค่าพารามิเตอร์ วิเคราะห์เกณฑ์ความปลอดภัยแบบไดนามิก และออกรายงานสรุปผล</p>
    </div>
""", unsafe_allow_html=True)

# 4. ส่วนกำหนดค่า (Custom Configurations Side/Expander)
st.subheader("⚙️ กำหนดค่าและเกณฑ์การตรวจเช็ก (Configuration)")

with st.expander("คลิกเพื่อตั้งค่าตัวแปรและเกณฑ์การวัดผล", expanded=True):
    col_cfg1, col_cfg2, col_cfg3 = st.columns(3)
    
    with col_cfg1:
        st.markdown("##### 1. ความเร็วตอบสนอง (Response Time)")
        max_latency = st.number_input("เกณฑ์สูงสุดที่ยอมรับได้ (ms)", value=200, step=10)
        actual_latency = st.number_input("ค่าที่วัดได้จริง (ms)", value=145, step=5)
        
    with col_cfg2:
        st.markdown("##### 2. อัตราความพร้อมใช้งาน (Uptime)")
        min_uptime = st.number_input("เกณฑ์ขั้นต่ำที่ยอมรับได้ (%)", value=99.0, step=0.1)
        actual_uptime = st.number_input("ค่าที่วัดได้จริง (%)", value=99.5, step=0.1)

    with col_cfg3:
        st.markdown("##### 3. การใช้งาน CPU (CPU Usage)")
        max_cpu = st.number_input("เกณฑ์สูงสุดที่ไม่เกิน (%)", value=80.0, step=5.0)
        actual_cpu = st.number_input("ค่าที่วัดได้จริง (%)", value=65.0, step=1.0)

    st.markdown("---")
    col_cfg4, col_cfg5 = st.columns(2)
    with col_cfg4:
        st.markdown("##### 4. สถานะไฟร์วอลล์ (Firewall)")
        firewall_status = st.toggle("เปิดใช้งาน Firewall", value=True)
    with col_cfg5:
        st.markdown("##### 5. ใบรับรอง SSL (SSL Certificate)")
        ssl_status = st.toggle("ใบรับรอง SSL สมบูรณ์", value=True)

# 5. ประมวลผลการคำนวณ (Evaluation Logic)
check_latency = actual_latency <= max_latency
check_uptime = actual_uptime >= min_uptime
check_cpu = actual_cpu <= max_cpu

items = [
    {
        "รายการตรวจสอบ": "ความเร็วตอบสนอง (Response Time)",
        "เกณฑ์ที่กำหนด": f"<= {max_latency} ms",
        "ค่าที่วัดได้": f"{actual_latency} ms",
        "ผลการตรวจ": "ผ่าน (PASS)" if check_latency else "ไม่ผ่าน (FAIL)"
    },
    {
        "รายการตรวจสอบ": "ความพร้อมใช้งาน (Uptime)",
        "เกณฑ์ที่กำหนด": f">= {min_uptime}%",
        "ค่าที่วัดได้": f"{actual_uptime}%",
        "ผลการตรวจ": "ผ่าน (PASS)" if check_uptime else "ไม่ผ่าน (FAIL)"
    },
    {
        "รายการตรวจสอบ": "การใช้งาน CPU",
        "เกณฑ์ที่กำหนด": f"<= {max_cpu}%",
        "ค่าที่วัดได้": f"{actual_cpu}%",
        "ผลการตรวจ": "ผ่าน (PASS)" if check_cpu else "ไม่ผ่าน (FAIL)"
    },
    {
        "รายการตรวจสอบ": "ไฟร์วอลล์ (Firewall)",
        "เกณฑ์ที่กำหนด": "ต้องเปิดใช้งาน",
        "ค่าที่วัดได้": "เปิดใช้งาน" if firewall_status else "ปิดใช้งาน",
        "ผลการตรวจ": "ผ่าน (PASS)" if firewall_status else "ไม่ผ่าน (FAIL)"
    },
    {
        "รายการตรวจสอบ": "ใบรับรอง SSL",
        "เกณฑ์ที่กำหนด": "ต้องสมบูรณ์",
        "ค่าที่วัดได้": "สมบูรณ์" if ssl_status else "ไม่สมบูรณ์",
        "ผลการตรวจ": "ผ่าน (PASS)" if ssl_status else "ไม่ผ่าน (FAIL)"
    }
]

df_results = pd.DataFrame(items)

# คำนวณสรุปผลภาพรวม
total_checks = len(items)
passed_checks = sum(1 for item in items if "ผ่าน (PASS)" in item["ผลการตรวจ"])
failed_checks = total_checks - passed_checks
pass_rate = (passed_checks / total_checks) * 100
is_overall_pass = failed_checks == 0

st.write("")
st.write("")

# 6. แสดงผลสรุปภาพรวม (Summary Dashboard)
st.subheader("📊 สรุปผลการประเมินภาพรวม")

# แสดง Banner สรุป ได้ / ไม่ได้
if is_overall_pass:
    st.markdown(f"""
        <div class="status-banner-pass">
            🎉 <strong>สรุปผลภาพรวม: ผ่านเกณฑ์ทั้งหมด (PASSED)</strong> — ผ่าน {passed_checks}/{total_checks} รายการคิดเป็น {pass_rate:.0f}% ระบบพร้อมใช้งาน
        </div>
    """, unsafe_allow_html=True)
else:
    st.markdown(f"""
        <div class="status-banner-fail">
            ⛔ <strong>สรุปผลภาพรวม: ไม่ผ่านเกณฑ์ (FAILED)</strong> — มีรายการที่ไม่ผ่าน {failed_checks} รายการ (ผ่าน {passed_checks}/{total_checks} คิดเป็น {pass_rate:.0f}%) กรุณาปรับแก้ไข
        </div>
    """, unsafe_allow_html=True)

# การ์ดแสดงสถิติสรุปตัวเลข
col_sum1, col_sum2, col_sum3, col_sum4 = st.columns(4)

with col_sum1:
    st.markdown(f"""
        <div class="metric-card">
            <div class="metric-value" style="color: #3B82F6;">{total_checks}</div>
            <div class="metric-label">รายการตรวจสอบทั้งหมด</div>
        </div>
    """, unsafe_allow_html=True)

with col_sum2:
    st.markdown(f"""
        <div class="metric-card">
            <div class="metric-value" style="color: #10B981;">{passed_checks}</div>
            <div class="metric-label">จำนวนที่ผ่าน (PASS)</div>
        </div>
    """, unsafe_allow_html=True)

with col_sum3:
    st.markdown(f"""
        <div class="metric-card">
            <div class="metric-value" style="color: #EF4444;">{failed_checks}</div>
            <div class="metric-label">จำนวนที่ไม่ผ่าน (FAIL)</div>
        </div>
    """, unsafe_allow_html=True)

with col_sum4:
    rate_color = "#10B981" if pass_rate == 100 else ("#F59E0B" if pass_rate >= 60 else "#EF4444")
    st.markdown(f"""
        <div class="metric-card">
            <div class="metric-value" style="color: {rate_color};">{pass_rate:.0f}%</div>
            <div class="metric-label">สัดส่วนความสำเร็จ</div>
        </div>
    """, unsafe_allow_html=True)

st.write("")

# 7. ตารางตารางแสดงผลเปรียบเทียบ
st.subheader("📋 ตารางเปรียบเทียบค่าที่ตั้งไว้ VS ค่าที่วัดได้จริง")
st.dataframe(df_results, use_container_width=True)

# 8. ส่งออกรายงาน
st.markdown("---")
col_exp1, col_exp2 = st.columns([3, 1])

with col_exp1:
    st.write("กดปุ่มเพื่อส่งออกผลการประเมินและค่าเกณฑ์ที่ตั้งไว้เป็นไฟล์รายงาน CSV")

with col_exp2:
    csv_data = df_results.to_csv(index=False).encode('utf-8-sig')
    st.download_button(
        label="📥 ดาวน์โหลดผลการสรุป (CSV)",
        data=csv_data,
        file_name=f"Evaluation_Summary_{datetime.date.today()}.csv",
        mime="text/csv",
        use_container_width=True
    )