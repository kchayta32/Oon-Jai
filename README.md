# 👵 อุ่นใจ (Oon-Jai) - AI Elder Care Companion

**"Empowering Seniors through Trust & Simplicity"**

อุ่นใจ เป็นระบบ AI ผู้ช่วยดูแลสุขภาพสำหรับผู้สูงอายุที่เน้นการสร้างความผูกพันและความใส่ใจ โดยใช้เทคโนโลยี Cloud-native จาก Microsoft Azure เพื่อสร้างประสบการณ์การใช้งานที่เข้าถึงง่าย (Accessible), ปลอดภัย (Secure) และมีความเป็นส่วนตัวสูง (Sovereign AI)

## 🌟 จุดเด่นของระบบ (Key Highlights)

- **Voice-First Experience:** เน้นการโต้ตอบด้วยเสียง (Speech-to-Text & Text-to-Speech) เพื่อลดช่องว่างในการใช้เทคโนโลยีของผู้สูงอายุ
- **Long-term Memory:** ใช้ Azure Cosmos DB ในการบันทึกความจำระยะยาว ทำให้ AI สามารถจดจำบริบท สุขภาพ และความชอบของผู้ใช้รายบุคคลได้อย่างแม่นยำ
- **Empathetic Brain:** ขับเคลื่อนด้วย Azure OpenAI (GPT-4o-mini) ที่ถูกปรับจูนให้มีความใจดี อบอุ่น และเข้าใจบริบทของสังคมผู้สูงอายุไทย
- **Health Insight Dashboard:** ระบบวิเคราะห์แนวโน้มสุขภาพอัตโนมัติจากประวัติการสนทนา เพื่อให้ผู้ดูแลหรือแพทย์ติดตามอาการได้อย่างรวดเร็ว
- **Elder-Centric Design:** UI/UX ออกแบบตามมาตรฐาน Microsoft Fluent Design โดยเน้นปุ่มขนาดใหญ่ สีที่มี Contrast สูง และการเข้าถึงที่ง่ายที่สุด

## 🏗️ เทคโนโลยีที่ใช้ (Tech Stack)

- **AI Engine:** Azure OpenAI Service (GPT-4o-mini)
- **Memory Store:** Azure Cosmos DB (NoSQL)
- **Voice Interface:** Azure AI Speech (STT & TTS)
- **Backend:** FastAPI (Python)
- **Frontend Demo:** HTML5, Tailwind CSS, JavaScript (Single Page Application)
- **Monitoring:** Streamlit (Health Dashboard)

## 📁 โครงสร้างโปรเจกต์ (Project Structure)

```text
Oon-Jai/
├── mobile_demo/              # 📱 แอปพลิเคชันเดโมบนมือถือ (Full Prototype)
│   ├── app.py                 # Backend API (FastAPI)
│   └── templates/index.html   # Frontend (Fluent UI / Tailwind)
├── test-azure/                # ⚙️ ระบบ Core และ Dashboard วิเคราะห์ผล
│   ├── oonjai_core.py         # Logic การทำงานหลัก (Voice-Memory-Think-Speak)
│   └── dashboard.py           # Dashboard สำหรับติดตามสุขภาพ (Streamlit)
└── stitch_oon_jai_elder_care_companion/ # 🎨 ไฟล์ออกแบบและ Prototype เดิม
    └── ...
```

## 🚀 การติดตั้งและใช้งาน (Installation)

### 1. สิ่งที่ต้องมี (Prerequisites)
- Python 3.9+
- Azure Subscription (OpenAI, Cosmos DB, Speech Services)

### 2. การตั้งค่าสภาพแวดล้อม
```bash
pip install fastapi uvicorn openai azure-cosmos jinja2 streamlit
```

### 3. กำหนดค่า Configuration
แก้ไขค่าในไฟล์ `app.py` หรือ `oonjai_core.py`:
- `COSMOS_ENDPOINT` & `COSMOS_KEY`
- `OAI_ENDPOINT` & `OAI_KEY` & `OAI_DEPLOYMENT`

### 4. เริ่มต้นทำงาน
**สำหรับ Mobile Demo:**
```bash
cd mobile_demo
python app.py
# เข้าใช้งานที่ http://localhost:8000
```

**สำหรับ Core System & Dashboard:**
```bash
cd test-azure
python oonjai_core.py        # รันระบบผู้ช่วย
streamlit run dashboard.py   # รันหน้าจอวิเคราะห์ผล
```

## 🛡️ ความเป็นส่วนตัวและความปลอดภัย (Data Sovereignty)
ข้อมูลการสนทนาทั้งหมดถูกจัดเก็บในรูปแบบ Partitioned Data ตาม `user_id` บน Azure Cosmos DB เพื่อให้มั่นใจว่าข้อมูลของผู้ใช้แต่ละรายถูกแยกออกจากกันอย่างชัดเจน และถูกจัดเก็บภายใน Azure Region ที่มีความปลอดภัยสูงสุด

---
*Project Oon-Jai 2026 - Developed with ❤️ and Azure AI*
