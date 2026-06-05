from agno.tools.yfinance import YFinanceTools
from agno.agent import Agent
from agno.models.groq import Groq
from dotenv import load_dotenv

load_dotenv()
def financeagent(previous_conversations,current_userquery):
    prompt=f'''
            old_conversation:{previous_conversations},
            current_userquery:{current_userquery}
finally give me your response based on the query, chat history and from your understandings
            '''
    FinanceAgent=Agent(
        name="Finance Agent",
        role="You're an Finance AI Assistant",
        model=Groq(id="openai/gpt-oss-120b"),
        tools=[YFinanceTools(enable_analyst_recommendations=True,enable_company_info=True,
                            enable_company_news=True,
                            enable_stock_fundamentals=True,
                            enable_stock_price=True,
                            enable_technical_indicators=True,
                            enable_income_statements=True,
                            enable_historical_prices=True,
                            enable_key_financial_ratios=True)],
        tool_call_limit=10,
        instructions=["Always include Source","Always provide a disclaimer to consult an proffesional finance assistant","follow this format (advice,risk mitigation,disclaimer)","If the user's input is incomplete, unclear, or insufficient, ask follow-up questions before answering."],
        markdown=True                    
    )
    r=FinanceAgent.run(prompt)
    print(r.content)
    return r.content