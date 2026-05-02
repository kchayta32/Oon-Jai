import streamlit as st
from azure.cosmos import CosmosClient
import pandas as pd
from datetime import datetime
from openai import AzureOpenAI

# ==============================================================================
# ⚙️ CONFIGURATION (ใช้ชุดเดียวกับ oonjai_core.py)
# ==============================================================================
CONFIG = {
    "COSMOS_ENDPOINT": "https://cosmos-oonjai-db-001.documents.azure.com:443/",
    "COSMOS_KEY": "ใส่-Cosmos-Key-ของคุณที่นี่",
    "COSMOS_DB": "OonJaiData",
    "COSMOS_CONTAINER": "ChatHistory",
    
    "OAI_ENDPOINT": "https://oai-oonjai-eastus-001.openai.azure.com/",
    "OAI_KEY": "ใส่-OpenAI-Key-ของคุณที่นี่",
    "OAI_DEPLOYMENT": "gpt-4o-mini-deploy",
    "OAI_VERSION": "2024-12-01-preview"
}


# Setup Page Config
st.set_page_config(
    page_title="OonJai Memory Dashboard",
    page_icon="👵",
    layout="wide"
)

# Custom CSS for a professional look
st.markdown("""
    <<stylestyle>
    .main {
        background-color: #f5f7f9;
    }
    .stChatMessage {
        border-radius: 15px;
        padding: 10px;
        margin-bottom: 10px;
    }
    .user-bubble {
        background-color: #e1f5fe;
        border-right: 5px solid #0288d1;
    }
    .ai-bubble {
        background-color: #f3e5f5;
        border-left: 5px solid #7b1fa2;
    }
    </style>
    """, unsafe_allow_html=True)

# --------------------------------------------------------------------------
# 🧠 HEALTH ANALYSIS ENGINE
# --------------------------------------------------------------------------
def analyze_health_trends(history):
    try:
        client = AzureOpenAI(
            api_version=CONFIG["OAI_VERSION"],
            azure_endpoint=CONFIG["OAI_ENDPOINT"],
            api_key=CONFIG["OAI_KEY"]
        )
        
        # แปลง history เป็น text สำหรับ AI วิเคราะห์
        chat_text = "\n".join([f"{m['role']}: {m['content']}" for m in history])
        
        prompt = (
            "คุณคือผู้เชี่ยวชาญด้านการวิเคราะห์สุขภาพ (Health Data Analyst) "
            "จงวิเคราะห์ประวัติการสนทนาระหว่างผู้ป่วยกับ AI ผู้ช่วย 'อุ่นใจ' ต่อไปนี้ "
            "และสรุปแนวโน้มสุขภาพในรูปแบบดังนี้:\n"
            "1. 💊 การรับประทานยา: (ปกติ/ลืม/มีปัญหาอะไร)\n"
            "2. 🌡️ อาการทางกาย: (มีอาการอะไรใหม่ๆ หรืออาการเดิมดีขึ้นอย่างไร)\n"
            "3. 🧠 สภาพจิตใจและอารมณ์: (มีความกังวล/เศร้า/ร่าเริง)\n"
            "4. ⚠️ ข้อควรระวังเร่งด่วน: (มีจุดไหนที่ต้องแจ้งแพทย์ทันทีหรือไม่)\n"
            "5. 🌟 คะแนนสุขภาพโดยรวม: (1-10 และเหตุผลสั้นๆ)\n\n"
            "ประวัติการคุย:\n"
            f"{chat_text}"
        )
        
        response = client.chat.completions.create(
            model=CONFIG["OAI_DEPLOYMENT"],
            messages=[{"role": "system", "content": "You are a professional medical analyst."},
                      {"role": "user", "content": prompt}],
            temperature=0.5
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"ไม่สามารถวิเคราะห์ข้อมูลได้ในขณะนี้: {e}"

# --------------------------------------------------------------------------
# 🗄️ DATA FETCHING
# --------------------------------------------------------------------------
def get_chat_history(user_id):
    try:
        client = CosmosClient(CONFIG["COSMOS_ENDPOINT"], CONFIG["COSMOS_KEY"])
        database = client.get_database_client(CONFIG["COSMOS_DB"])
        container = database.get_container_client(CONFIG["COSMOS_CONTAINER"])
        
        # ดึงข้อมูลโดยเรียงตาม timestamp จากเก่าไปใหม่
        query = f"SELECT * FROM c WHERE c.user_id = '{user_id}' ORDER BY c.timestamp ASC"
        items = list(container.query_items(query=query, enable_cross_partition_query=True))
        return items
    except Exception as e:
        st.error(f"Error connecting to Cosmos DB: {e}")
        return []

# --------------------------------------------------------------------------
# 🎨 UI LAYOUT
# --------------------------------------------------------------------------
st.title("👵 OonJai Memory Dashboard")
st.subheader("ระบบตรวจสอบความทรงจำระยะยาว (Azure Cosmos DB State Store)")

# Sidebar สำหรับเลือก User
with st.sidebar:
    st.header("Settings")
    target_user = st.text_input("Enter User ID", value="user_001")
    st.info("ระบบจะดึงข้อมูลจาก partitionKye: user_id ใน Azure Cosmos DB เพื่อโชว์ Sovereignty ของข้อมูลรายบุคคล")
    if st.button("Refresh Data"):
        st.rerun()

# Main Content
if target_user:
    history = get_chat_history(target_user)
    
    if not history:
        st.warning(f"ไม่พบประวัติการสนทนาสำหรับ User: {target_user}")
    else:
        # Display stats
        col1, col2, col3 = st.columns(3)
        col1.metric("Total Messages", len(history))
        col2.metric("User ID", target_user)
        col3.metric("Storage", "Azure Cosmos DB")

        st.divider()
        
        # --- New: Health Insight Section ---
        st.markdown("### 🩺 Health Trend Analysis")
        if st.button("✨ วิเคราะห์แนวโน้มสุขภาพตอนนี้"):
            with st.spinner("อุ่นใจกำลังวิเคราะห์ข้อมูลสุขภาพจากความทรงจำ..."):
                analysis = analyze_health_trends(history)
                st.info(analysis)
        st.divider()
        
        st.markdown(f"### 💬 Conversation Log for {target_user}")

        # Render Chat-like Interface
        for msg in history:
            role = msg.get("role", "unknown")
            content = msg.get("content", "")
            timestamp = msg.get("timestamp", "N/A")
            
            with st.chat_message(role):
                st.markdown(f"**{ '👤 User' if role == 'user' else '🤖 อุ่นใจ' }**\n\n{content}")
                st.caption(f"Time: {timestamp}")

        # Data Table for Technical View (Show the Judge the actual JSON)
        with st.expander("🔍 View Raw JSON Data (Technical View)"):
            df = pd.DataFrame(history)
            st.dataframe(df, use_container_width=True)

else:
    st.info("กรุณาใส่ User ID ในแถบด้านข้างเพื่อดูประวัติการสนทนา")

# Footer
st.markdown("---")
st.caption("Powered by Azure OpenAI, Azure AI Speech & Azure Cosmos DB | Project Oon-Jai 2026")
