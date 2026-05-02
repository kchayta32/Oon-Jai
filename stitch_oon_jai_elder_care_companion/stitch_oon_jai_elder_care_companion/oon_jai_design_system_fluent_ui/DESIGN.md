---
name: Oon-Jai Design System (Fluent UI)
colors:
  surface: '#faf9f8'
  surface-dim: '#dadad9'
  surface-bright: '#faf9f8'
  surface-container-lowest: '#ffffff'
  surface-container-low: '#f4f3f2'
  surface-container: '#efeeed'
  surface-container-high: '#e9e8e7'
  surface-container-highest: '#e3e2e1'
  on-surface: '#1a1c1c'
  on-surface-variant: '#404752'
  inverse-surface: '#2f3130'
  inverse-on-surface: '#f1f0ef'
  outline: '#717783'
  outline-variant: '#c0c7d4'
  surface-tint: '#0060ab'
  primary: '#005faa'
  on-primary: '#ffffff'
  primary-container: '#0078d4'
  on-primary-container: '#ffffff'
  inverse-primary: '#a3c9ff'
  secondary: '#006e06'
  on-secondary: '#ffffff'
  secondary-container: '#91f77e'
  on-secondary-container: '#007306'
  tertiary: '#af2e00'
  on-tertiary: '#ffffff'
  tertiary-container: '#da3c03'
  on-tertiary-container: '#ffffff'
  error: '#ba1a1a'
  on-error: '#ffffff'
  error-container: '#ffdad6'
  on-error-container: '#93000a'
  primary-fixed: '#d3e3ff'
  primary-fixed-dim: '#a3c9ff'
  on-primary-fixed: '#001c39'
  on-primary-fixed-variant: '#004883'
  secondary-fixed: '#94fa81'
  secondary-fixed-dim: '#79dd68'
  on-secondary-fixed: '#002200'
  on-secondary-fixed-variant: '#005303'
  tertiary-fixed: '#ffdbd1'
  tertiary-fixed-dim: '#ffb5a0'
  on-tertiary-fixed: '#3b0900'
  on-tertiary-fixed-variant: '#872100'
  background: '#faf9f8'
  on-background: '#1a1c1c'
  surface-variant: '#e3e2e1'
  text-primary: '#201F1E'
  surface-card: '#FFFFFF'
  azure-bg: '#0078D4'
  user-chat-bubble: '#E1F5FE'
  success-green: '#107C10'
  emergency-red: '#D83B01'
typography:
  display:
    fontFamily: Inter
    fontSize: 32px
    fontWeight: '800'
    lineHeight: '1.2'
  headline-lg:
    fontFamily: Inter
    fontSize: 28px
    fontWeight: '700'
    lineHeight: '1.3'
  headline-md:
    fontFamily: Inter
    fontSize: 24px
    fontWeight: '700'
    lineHeight: '1.4'
  body-lg:
    fontFamily: Inter
    fontSize: 20px
    fontWeight: '400'
    lineHeight: '1.6'
  body-md:
    fontFamily: Inter
    fontSize: 18px
    fontWeight: '400'
    lineHeight: '1.6'
  label-lg:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: '600'
    lineHeight: '1.2'
    letterSpacing: 0.02em
rounded:
  sm: 0.25rem
  DEFAULT: 0.5rem
  md: 0.75rem
  lg: 1rem
  xl: 1.5rem
  full: 9999px
spacing:
  unit: 8px
  container-margin: 24px
  gutter: 16px
  card-padding: 32px
  touch-target-min: 56px
---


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
