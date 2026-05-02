# 👵 ระบบ "อุ่นใจ" (Oon-Jai) - AI ผู้ช่วยดูแลสุขภาพที่อบอุ่น

**อุ่นใจ** เป็นระบบ AI ผู้ช่วยดูแลสุขภาพที่ออกแบบมาเพื่อสร้างความผูกพันและความใส่ใจให้กับผู้ใช้งาน โดยเน้นการใช้เสียง (Voice-First) และความสามารถในการจดจำข้อมูลผู้ใช้ในระยะยาว (Long-term Memory) เพื่อวิเคราะห์แนวโน้มสุขภาพและให้คำแนะนำที่เหมาะสมกับแต่ละบุคคล

## 🌟 คุณสมบัติเด่น (Key Features)
- **👂 Voice-to-Voice Interaction:** รองรับการรับคำสั่งด้วยเสียง (Speech-to-Text) และการโต้ตอบด้วยเสียงที่นุ่มนวล (Text-to-Speech) ผ่าน Azure AI Speech
- **🧠 Long-term Memory:** จดจำประวัติการสนทนาและข้อมูลส่วนบุคคลของผู้ใช้ด้วย Azure Cosmos DB ทำให้ AI สามารถเรียกคืนบริบทเก่าๆ มาใช้ในการสนทนาได้ (Personalized Experience)
- **🚀 Brain powered by Azure OpenAI:** ใช้โมเดล GPT-4o-mini ในการประมวลผลคำตอบที่มีความฉลาดและมีความเห็นอกเห็นใจ (Empathy)
- **🩺 Health Insight Dashboard:** มีระบบ Dashboard สำหรับผู้ดูแลหรือแพทย์ เพื่อติดตามประวัติการสนทนา และสรุปแนวโน้มสุขภาพอัตโนมัติ (Health Trend Analysis) โดยใช้ AI วิเคราะห์ข้อมูลจากความทรงจำ

## 🏗️ สถาปัตยกรรมระบบ (Architecture)
ระบบทำงานร่วมกับ Azure AI Services ดังนี้:
- **Azure AI Speech:** จัดการเรื่องการฟัง (STT) และการพูด (TTS)
- **Azure OpenAI Service:** ประมวลผลภาษาธรรมชาติ (NLP) และวิเคราะห์ข้อมูลสุขภาพ
- **Azure Cosmos DB:** ทำหน้าที่เป็น State Store จัดเก็บความทรงจำระยะยาว (Memory) โดยแบ่ง Partition ตาม `user_id`

## 📁 โครงสร้างโปรเจกต์ (Project Structure)
```text
test-azure/
├── oonjai_core.py    # ระบบหลักของ AI อุ่นใจ (Voice Interface & Logic)
└── dashboard.py      # หน้าจอติดตามผลและวิเคราะห์แนวโน้มสุขภาพ (Streamlit)
```

## 🚀 วิธีการติดตั้งและใช้งาน (Getting Started)

### 1. สิ่งที่ต้องเตรียม (Prerequisites)
- Python 3.9+
- Azure Subscription (พร้อมการเข้าถึง Azure OpenAI, Cosmos DB และ AI Speech)

### 2. การติดตั้ง Library ที่จำเป็น
```bash
pip install azure-cosmos azure-cognitiveservices-speech openai streamlit pandas
```

### 3. การตั้งค่า (Configuration)
แก้ไขค่าใน `CONFIG` ภายในไฟล์ `oonjai_core.py` และ `dashboard.py` ให้เป็นค่าของคุณ:
- `COSMOS_ENDPOINT` & `COSMOS_KEY`
- `SPEECH_KEY` & `SPEECH_REGION`
- `OAI_ENDPOINT` & `OAI_KEY` & `OAI_DEPLOYMENT`

### 4. เริ่มต้นใช้งาน

#### 🟢 รันระบบผู้ช่วยอุ่นใจ (Voice AI):
```bash
python oonjai_core.py
```
*หมายเหตุ: ต้องมีไมโครโฟนและลำโพงที่ใช้งานได้*

#### 🔵 รันหน้าจอ Dashboard (Health Insight):
```bash
streamlit run dashboard.py
```

## 🛠️ การทำงานของระบบ (Workflow)
**Voice AI Workflow:**
`Listen (STT)` $\rightarrow$ `Retrieve Memory (Cosmos DB)` $\rightarrow$ `Think (Azure OpenAI)` $\rightarrow$ `Speak (TTS)`

**Dashboard Workflow:**
`Fetch User History (Cosmos DB)` $\rightarrow$ `AI Health Analysis (OpenAI)` $\rightarrow$ `Visualize Health Trends`

---
*Project Oon-Jai 2026 - Developed with Azure AI*
