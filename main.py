from fastapi import FastAPI, HTTPException
from models import ChatRequest, ChatResponse
from agent import generate_reply
import logging

app = FastAPI(title="SHL Agent Service")


logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

@app.get("/health")
def health_check():
    return {"status": "ok"}

@app.post("/chat", response_model=ChatResponse)
def chat_endpoint(request: ChatRequest):
    try:
        if not request.messages:
            raise HTTPException(status_code=400, detail="Messages list cannot be empty.")
        
        response_data = generate_reply(request.messages)
        return ChatResponse(**response_data)
    except Exception as e:
        logger.error(f"Error processing chat: {e}")
        
        return ChatResponse(
            reply="I encountered an error processing your request.",
            recommendations=[],
            end_of_conversation=False
        )

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
