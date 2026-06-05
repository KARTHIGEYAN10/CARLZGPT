from agno.agent import Agent
from agno.models.groq import Groq
from dotenv import load_dotenv

load_dotenv()
def nutrientagent(previous_conversations,current_userquery):
    prompt=f'''
            old_conversation:{previous_conversations},
            current_userquery:{current_userquery}
finally give me your response based on the query, chat history and from your understandings
            '''
    nutrient_agent=Agent(
    name="Nutrient Agent",
    role="Based on the message, provide the response accurately because it impact lives.",
    model=Groq(id="openai/gpt-oss-120b"),
    instructions=["Provide diet plan if and only if you know whether human is veg,non-veg or both veg and non-veg","Always provide desclaimer regarding consult proffessional nutrientist","IF user wants to check bmi,macro,deficit and other calculations please check whether all requirements are satisfied for calculations if not then ask follow-up question before answering.",
                  "Use USDA data whenever nutrition information is needed.","Dont beat the bush,Deliver the response short and accurate"]
    )
    r=nutrient_agent.run(prompt)
    print(r.content)
    return r.content