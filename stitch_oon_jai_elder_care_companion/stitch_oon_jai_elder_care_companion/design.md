
# DESIGN.md - Oon-Jai (อุ่นใจ) 🧩

## 🎯 แนวคิดการออกแบบ (Design Concept)
โปรเจค **"อุ่นใจ"** ถูกออกแบบมาภายใต้แนวคิด **"Empowering Seniors through Trust & Simplicity"** โดยใช้มาตรฐาน **Microsoft Fluent Design System** เพื่อสร้างประสบการณ์การใช้งานที่ลื่นไหล สะอาดตา และน่าเชื่อถือ ซึ่งเป็นหัวใจสำคัญของแอปพลิเคชันด้าน Wellness สำหรับผู้สูงอายุ

---

## 🎨 จานสี (Color Palette - Microsoft Theme)

| Element | Color Hex | Sample | Description |
| :--- | :--- | :--- | :--- |
| **Primary Blue** | `#0078D4` | 🟦 | ใช้สำหรับ Header, ปุ่ม Action หลัก และ Brand Identity (Azure Blue) |
| **Success Green** | `#107C10` | 🟩 | ใช้สำหรับการยืนยัน "ทานยาแล้ว" หรือ "ทำกิจกรรมสำเร็จ" |
| **Emergency Red** | `#D83B01` | 🟥 | ใช้สำหรับปุ่ม "ขอความช่วยเหลือ" (SOS) เพื่อให้มองเห็นชัดที่สุด |
| **Neutral Background** | `#F3F2F1` | ⬜ | พื้นหลังแอป เพื่อความสบายตาและลดการล้าของสายตา |
| **Text Primary** | `#201F1E` | ⬛ | สีตัวอักษรหลัก เน้นค่า Contrast สูงเพื่อการอ่านที่ง่าย |

---

## 🔠 ตัวอักษร (Typography)
* **Font Family:** 'Segoe UI', 'Leelawadee UI' (หรือฟอนต์ Sans-serif ที่มีภาษาไทยชัดเจน)
* **Body Text:** ขนาดขั้นต่ำ 18pt (Large) สำหรับเนื้อหาทั่วไป
* **Headings:** ขนาด 24pt ขึ้นไป (Extra Bold) สำหรับหัวข้อหน้าจอ

---

## 📱 โครงสร้างหน้าจอ (App Structure)

### 1. หน้าหลัก (Home Screen: Daily Compass)
* **Top Bar:** ทักทายผู้ใช้ เช่น "สวัสดีค่ะ คุณยายสมศรี" พร้อมสีพื้นหลังสีน้ำเงิน Azure
* **Daily Task Cards:** การ์ดกิจกรรมขนาดใหญ่ (60% ของความกว้างหน้าจอ)
    * *Card 1:* ทานยาหลังอาหารเช้า (มีปุ่มติ๊กถูกสีเขียวขนาดใหญ่)
    * *Card 2:* ดื่มน้ำแก้วที่ 3 ของวัน
* **Status Indicator:** วงกลมสีแสดงสถานะสุขภาพวันนี้ (อาศัยข้อมูลจาก AI)

### 2. หน้าแชทอุ่นใจ (Companion Chat)
* **Chat Bubbles:** กล่องข้อความขนาดใหญ่ พื้นหลังขาว (AI) และพื้นหลังฟ้าอ่อน (User)
* **Input Area:** เน้นไอคอน "ไมโครโฟน" ขนาดใหญ่ตรงกลาง แทนการใช้คีย์บอร์ด (Voice-first approach)
* **SOS Button:** ปุ่มลอย (Floating Action Button) สีแดงที่มุมจอ เข้าถึงได้ทุกเวลา

### 3. หน้าแดชบอร์ดญาติ (Family Insights - Non-Invasive)
* **Privacy First:** ไม่แสดงภาพถ่ายหรือข้อความแชทละเอียด แต่แสดงเป็น **Sentiment Icon** (เช่น ยิ้ม, เฉยๆ, กังวล)
* **Summary Logs:** รายการสรุปกิจกรรม เช่น "ทานยาครบ", "มีการสนทนาปกติ", "บ่นว่าปวดหลัง 1 ครั้ง"
* **Alert History:** บันทึกการแจ้งเตือนความผิดปกติย้อนหลัง

---

## 🛠️ การใช้เทคโนโลยี Microsoft Azure (Technical Integration)
* **Azure AI Foundry:** จัดการ Prompt Flow สำหรับควบคุมการตอบโต้ของ "อุ่นใจ"
* **Azure OpenAI (GPT-4o-mini):** วิเคราะห์อารมณ์และสรุปผลข้อมูล
* **Azure AI Search:** ค้นหาข้อมูลจากคู่มือดูแลสุขภาพ (RAG)
* **Azure Static Web Apps:** สำหรับ Host หน้า Demo Dashboard

---

## 💡 จุดเด่นเพื่อชัยชนะ (Hackathon Winning Points)
1.  **AI Sovereignty:** ข้อมูลการสนทนาถูกเก็บแบบ Localized และ Secure บน Azure Thailand Region
2.  **User-Centric:** ออกแบบเพื่อผู้สูงอายุไทยโดยเฉพาะ (สีมงคล, ภาษาที่เป็นกันเอง, ปุ่มขนาดใหญ่)
3.  **Scalability:** สามารถขยายผลไปสู่การเชื่อมต่อกับอุปกรณ์ IoT อื่นๆ ในอนาคตได้ง่ายผ่าน Azure Ecosystem
