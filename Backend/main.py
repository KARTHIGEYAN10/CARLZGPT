from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from Agents.webSearch import websearch
from Agents.finance import financeagent
from Agents.IntentAgent import intentagent
from Agents.nutrient import nutrientagent
from Agents.codeSearch import codeAgent

app=FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
print("hello")

class chatrequest(BaseModel):
    conversations: list
    current_user_input: str
@app.post("/chat")
async def chatfunc(req:chatrequest):
    intentresponse=intentagent(req.current_user_input)
    if(intentresponse == "nutrient"):
        res=nutrientagent(req.conversations,req.current_user_input)
    elif(intentresponse == "coding"):
        res=codeAgent(req.conversations,req.current_user_input)
    elif(intentresponse == "finance"):
        res=financeagent(req.conversations,req.current_user_input)
    else:
        res=websearch(req.conversations,req.current_user_input)
    print(intentresponse)
    return {"response":res}
