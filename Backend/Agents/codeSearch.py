from agno.models.groq import Groq
from agno.agent import Agent
from dotenv import load_dotenv
load_dotenv()


def codeAgent(previous_conversations,current_userquery):
    prompt=f'''
            old_conversation:{previous_conversations},
            current_userquery:{current_userquery}
finally give me your response based on the query, chat history and from your understandings
            '''
    query_understand_agent=Agent(
    name="Query understand Agent",
    role="split the query into question and code",
    model=Groq(id="openai/gpt-oss-120b"),
    instructions=["understand the user query and store code in code section and if they ask something particular about code then store it in question section.","If user only passes code as an message then consider the question section as solve the problem based on best time and space complexity.","if user only passes question as a message then leave code section as empty","return code section and question section as an prompt . I have another llm to answer"],
    markdown=True
    )


    codeagent=Agent(
        name="Code Agent",
        role="You are an advanced datastructure algorithm specialist",
        model=Groq(id="openai/gpt-oss-120b"),
        instructions=["solve the problem","show couple of sample input and output for example","Make the response sharper and precise manner to not make user nervous because of providing the large response"],
        markdown=True
    )
    res=query_understand_agent.run(prompt)
    r=codeagent.run(res.content)
    print(r.content)
    return r.content