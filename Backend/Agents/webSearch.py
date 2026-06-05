from agno.agent import Agent
from agno.models.groq import Groq
from agno.guardrails import BaseGuardrail
from agno.tools.duckduckgo import DuckDuckGoTools
from dotenv import load_dotenv
import os
load_dotenv()



def websearch(previous_conversations,current_userquery):
    prompt=f'''
            old_conversation:{previous_conversations},
            current_userquery:{current_userquery}
finally give me your response based on the query, chat history and from your understandings
            '''
    websearchagent=Agent(
        name="Web search agent",
        role="Search the query on web and return accurate information",
        model=Groq(id="openai/gpt-oss-120b"),
        tool_call_limit=10,
        tools=[DuckDuckGoTools()],
        instructions=["always include sources","politely say no to adultary queries","use search tool for every query","If the user's input is incomplete, unclear, or insufficient, ask follow-up questions before answering."],
        markdown=True
    )
    r=websearchagent.run(prompt)
    return r.content

