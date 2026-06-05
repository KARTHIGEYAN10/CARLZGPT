from agno.models.groq import Groq
from agno.agent import Agent
from dotenv import load_dotenv
load_dotenv()

def intentagent(current_user_input):
    intentagent=Agent(
    name="Intent Agent",
    role="Find the intent from the user query or message",
    model=Groq(id="openai/gpt-oss-120b"),
    instructions=["if the message is about general (definition,explanation,meaning) findings then just return response as websearch",
                  "If message is related coding then return response as coding",
                  "If the message is about finance or business then return response as finance",
                  "If the message is related to nutrient,diet or other human wellbeing then return response as nutrient"]
    )
    query=f'''{current_user_input}
            '''
    r=intentagent.run(query)
    print(r.content)
    return r.content