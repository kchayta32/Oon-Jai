import os
import datetime
from azure.cosmos import CosmosClient, PartitionKey
import azure.cognitiveservices.speech as speechsdk
from openai import AzureOpenAI

# ==============================================================================
# ⚙️ CONFIGURATION (แนะนำให้ใช้ Environment Variables ในระยะยาว)
# ==============================================================================
CONFIG = {
    "COSMOS_ENDPOINT": "https://cosmos-oonjai-db-001.documents.azure.com:443/",
    "COSMOS_KEY": "ใส่-Cosmos-Key-ของคุณที่นี่",
    "COSMOS_DB": "OonJaiData",
    "COSMOS_CONTAINER": "ChatHistory",
    
    "SPEECH_KEY": "ใส่-Speech-Key-ของคุณที่นี่",
    "SPEECH_REGION": "southeastasia",
    
    "OAI_ENDPOINT": "https://oai-oonjai-eastus-001.openai.azure.com/",
    "OAI_KEY": "ใส่-OpenAI-Key-ของคุณที่นี่",
    "OAI_DEPLOYMENT": "gpt-4o-mini-deploy",
    "OAI_VERSION": "2024-12-01-preview"
}

class OonJaiAssistant:
    def __init__(self):
        # 1. Setup Cosmos DB (Memory)
        self.cosmos_client = CosmosClient(CONFIG["COSMOS_ENDPOINT"], CONFIG["COSMOS_KEY"])
        self.database = self.cosmos_client.get_database_client(CONFIG["COSMOS_DB"])
        # สร้าง Container ถ้ายังไม่มี (PartitionKey เป็น user_id เพื่อให้แยกความจำรายบุคคลได้)
        try:
            self.container = self.database.get_container_client(CONFIG["COSMOS_CONTAINER"])
        except:
            self.container = self.database.create_container(
                id=CONFIG["COSMOS_CONTAINER"], 
                partition_key=PartitionKey(path="/user_id")
            )

        # 2. Setup Azure OpenAI (Brain)
        self.ai_client = AzureOpenAI(
            api_version=CONFIG["OAI_VERSION"],
            azure_endpoint=CONFIG["OAI_ENDPOINT"],
            api_key=CONFIG["OAI_KEY"]
        )

        # 3. Setup AI Speech (Senses)
        speech_config = speechsdk.SpeechConfig(subscription=CONFIG["SPEECH_KEY"], region=CONFIG["SPEECH_REGION"])
        # ปรับเสียงให้มีความนุ่มนวล/ใจดี (ใช้เสียงภาษาไทย)
        speech_config.speech_synthesis_voice_name = "th-TH-PremwadeeNeural" 
        self.speech_config = speech_config

    # --------------------------------------------------------------------------
    # 🧠 MEMORY FUNCTIONS
    # --------------------------------------------------------------------------
    def save_memory(self, user_id, role, content):
        """บันทึกข้อความลง Cosmos DB"""
        item = {
            "id": str(datetime.datetime.utcnow().timestamp()),
            "user_id": user_id,
            "role": role,
            "content": content,
            "timestamp": str(datetime.datetime.utcnow())
        }
        self.container.create_item(body=item)

    def get_context(self, user_id, limit=5):
        """ดึงประวัติการคุยล่าสุดเพื่อสร้าง Context ให้ AI"""
        query = f"SELECT * FROM c WHERE c.user_id = '{user_id}' ORDER BY c.timestamp DESC"
        items = list(self.container.query_items(query=query, enable_cross_partition_query=True))
        
        # จัดเรียงให้ถูกต้อง (เก่าไปใหม่) และจำกัดจำนวน
        history = items[:limit][::-1]
        return [{"role": item["role"], "content": item["content"]} for item in history]

    # --------------------------------------------------------------------------
    # 🗣️ SPEECH FUNCTIONS
    # --------------------------------------------------------------------------
    def listen(self):
        """แปลงเสียงพูดจากไมค์เป็นข้อความ (STT)"""
        print("👂 อุ่นใจกำลังฟังอยู่ค่ะ... (พูดได้เลย)")
        audio_config = speechsdk.audio.AudioConfig(use_default_microphone=True)
        recognizer = speechsdk.SpeechRecognizer(speech_config=self.speech_config, audio_config=audio_config)
        
        result = recognizer.recognize_once_async().get()
        if result.reason == speechsdk.ResultReason.RecognizedSpeech:
            return result.text
        return None

    def speak(self, text):
        """แปลงข้อความกลับเป็นเสียงพูด (TTS)"""
        print(f"🤖 อุ่นใจ: {text}")
        synthesizer = speechsdk.SpeechSynthesizer(speech_config=self.speech_config)
        synthesizer.speak_text_async(text).get()

    # --------------------------------------------------------------------------
    # 🚀 MAIN WORKFLOW
    # --------------------------------------------------------------------------
    def chat_cycle(self, user_id="user_001"):
        """Loop การทำงาน: ฟัง -> จำ -> คิด -> พูด"""
        # 1. Listen (STT)
        user_text = self.listen()
        if not user_text:
            print("❌ ไม่ได้ยินเสียง หรือพูดไม่ชัดค่ะ")
            return

        print(f"👤 คุณ: {user_text}")
        self.save_memory(user_id, "user", user_text)

        # 2. Context (Memory)
        messages = [{"role": "system", "content": "คุณคือ 'อุ่นใจ' AI ผู้ช่วยดูแลสุขภาพที่ใจดีและอบอุ่น"}]
        messages.extend(self.get_context(user_id))
        messages.append({"role": "user", "content": user_text})

        # 3. Think (OpenAI)
        response = self.ai_client.chat.completions.create(
            model=CONFIG["OAI_DEPLOYMENT"],
            messages=messages,
            temperature=0.7
        )
        ai_text = response.choices[0].message.content
        self.save_memory(user_id, "assistant", ai_text)

        # 4. Speak (TTS)
        self.speak(ai_text)

# ==============================================================================
# 🏁 STARTING THE AI
# ==============================================================================
if __name__ == "__main__":
    oonjai = OonJaiAssistant()
    print("🌟 ระบบ 'อุ่นใจ' พร้อมทำงานแล้วค่ะ!")
    
    while True:
        try:
            oonjai.chat_cycle()
            print("-" * 30)
        except KeyboardInterrupt:
            print("\n👋 ปิดระบบอุ่นใจเรียบร้อยค่ะ")
            break
