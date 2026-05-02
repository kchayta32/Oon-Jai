import os
from fastapi import FastAPI, Request, HTTPException
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel
from openai import AzureOpenAI
from azure.cosmos import CosmosClient, PartitionKey
import datetime
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# ==============================================================================
# ⚙️ CONFIGURATION (Read from Environment Variables for Security)
# ==============================================================================
CONFIG = {
    "COSMOS_ENDPOINT": os.getenv("COSMOS_ENDPOINT", "https://your-account.documents.azure.com:443/"),
    "COSMOS_KEY": os.getenv("COSMOS_KEY", "your-actual-cosmos-key"),
    "COSMOS_DB": os.getenv("COSMOS_DB", "OonJaiData"),
    "COSMOS_CONTAINER": os.getenv("COSMOS_CONTAINER", "ChatHistory"),
    
    "OAI_ENDPOINT": os.getenv("OAI_ENDPOINT", "https://your-openai-endpoint.openai.azure.com/"),
    "OAI_KEY": os.getenv("OAI_KEY", "your-actual-openai-key"),
    "OAI_DEPLOYMENT": os.getenv("OAI_DEPLOYMENT", "gpt-4o-mini-deploy"),
    "OAI_VERSION": os.getenv("OAI_VERSION", "2024-12-01-preview")
}

app = FastAPI()
templates = Jinja2Templates(directory="templates")

# ------------------------------------------------------------------------------
# 🧠 AZURE CLIENTS SETUP
# ------------------------------------------------------------------------------
# Azure OpenAI Client
ai_client = AzureOpenAI(
    api_version=CONFIG["OAI_VERSION"],
    azure_endpoint=CONFIG["OAI_ENDPOINT"],
    api_key=CONFIG["OAI_KEY"]
)

# Azure Cosmos DB Client
cosmos_client = CosmosClient(CONFIG["COSMOS_ENDPOINT"], CONFIG["COSMOS_KEY"])
database = cosmos_client.get_database_client(CONFIG["COSMOS_DB"])
try:
    container = database.get_container_client(CONFIG["COSMOS_CONTAINER"])
except:
    container = database.create_container(
        id=CONFIG["COSMOS_CONTAINER"], 
        partition_key=PartitionKey(path="/user_id")
    )

# ------------------------------------------------------------------------------
# 📦 DATA MODELS
# ------------------------------------------------------------------------------
class ChatMessage(BaseModel):
    user_id: str
    text: str

class HealthAnalysisRequest(BaseModel):
    user_id: str

# ------------------------------------------------------------------------------
# 🚀 API ENDPOINTS
# ------------------------------------------------------------------------------

@app.get("/", response_class=HTMLResponse)
async def read_root(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/api/chat")
async def chat_endpoint(msg: ChatMessage):
    # 1. Save User Message
    timestamp = str(datetime.datetime.utcnow())
    container.create_item(body={
        "id": str(datetime.datetime.utcnow().timestamp()),
        "user_id": msg.user_id,
        "role": "user",
        "content": msg.text,
        "timestamp": timestamp
    })

    # 2. Retrieve Context (Memory)
    query = f"SELECT * FROM c WHERE c.user_id = '{msg.user_id}' ORDER BY c.timestamp DESC"
    items = list(container.query_items(query=query, enable_cross_partition_query=True))
    history = items[:5][::-1]
    
    messages = [{"role": "system", "content": "คุณคือ 'อุ่นใจ' AI ผู้ช่วยดูแลสุขภาพที่ใจดีและอบอุ่น สำหรับผู้สูงอายุ ใช้ภาษาที่สุภาพ เป็นกันเอง และให้กำลังใจ"}]
    messages.extend([{"role": item["role"], "content": item["content"]} for item in history])
    messages.append({"role": "user", "content": msg.text})

    # 3. Generate AI Response
    try:
        response = ai_client.chat.completions.create(
            model=CONFIG["OAI_DEPLOYMENT"],
            messages=messages,
            temperature=0.7
        )
        ai_text = response.choices[0].message.content

        # 4. Save AI Response
        container.create_item(body={
            "id": str(datetime.datetime.utcnow().timestamp()),
            "user_id": msg.user_id,
            "role": "assistant",
            "content": ai_text,
            "timestamp": timestamp
        })

        return {"response": ai_text}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/history/{user_id}")
async def get_history(user_id: str):
    query = f"SELECT * FROM c WHERE c.user_id = '{user_id}' ORDER BY c.timestamp ASC"
    items = list(container.query_items(query=query, enable_cross_partition_query=True))
    return items

@app.post("/api/analyze")
async def analyze_health(req: HealthAnalysisRequest):
    # Fetch history for analysis
    query = f"SELECT * FROM c WHERE c.user_id = '{req.user_id}' ORDER BY c.timestamp ASC"
    items = list(container.query_items(query=query, enable_cross_partition_query=True))
    chat_text = "\n".join([f"{m['role']}: {m['content']}" for m in items])
    
    prompt = (
        "คุณคือผู้เชี่ยวชาญด้านการวิเคราะห์สุขภาพ (Health Data Analyst) "
        "จงสรุปแนวโน้มสุขภาพของผู้ป่วยรายนี้จากประวัติการสนทนา โดยสรุปเป็นข้อๆ:\n"
        "1. การรับประทานยา\n2. อาการทางกาย\n3. สภาพจิตใจ\n4. ข้อควรระวังเร่งด่วน\n"
        "ประวัติการคุย:\n" + chat_text
    )
    
    response = ai_client.chat.completions.create(
        model=CONFIG["OAI_DEPLOYMENT"],
        messages=[{"role": "system", "content": "You are a medical analyst."},
                  {"role": "user", "content": prompt}],
        temperature=0.5
    )
    return {"analysis": response.choices[0].message.content}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
