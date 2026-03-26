from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from main import main

app = FastAPI(
    title="Health Chatbot API",
    description="A comprehensive API for a health chatbot, allowing users to ask health-related questions and receive informative responses.",
    version="1.0.0"
)


# ========== Configure CORS ==========
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all origins
    allow_credentials=True,
    allow_methods=["*"],  # Allow all methods
    allow_headers=["*"],  # Allow all headers
)


# schema for chat request
class ChatRequest(BaseModel):
    user_query: str = Field(
        ...,
        description="User's health-related question",
        examples=["I have a headache and fever, what should I do?"]
    )


@app.get("/")
def home():
    return {"message": "Welcome to the Health Chatbot API. Use the /chat endpoint to interact with the AI health assistant."}


@app.post("/chat")
def chat(chat_request: ChatRequest):
    try:
        agent = main()

        CONFIG = {"configurable": {"thread_id": "1"}}

        result = agent.invoke(
            {"messages": [
                {"role": "user", "content": chat_request.user_query}]},
            config=CONFIG
        )

    except Exception as e:
        raise HTTPException(
            status_code=500, detail=f"Error occurred: {str(e)}")

    return {"response": result["messages"][-1].content}
