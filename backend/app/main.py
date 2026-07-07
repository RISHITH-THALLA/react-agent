from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from models import ChatRequest
from agent import agent

app=FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/chat")

def chat(data: ChatRequest):

    response = agent.invoke({
        "messages": [
            ("user", data.question)
        ]
    })
    try:
         return {
            "answer": response["messages"][-1].content
        }
    except:
         return "not found"
    

   