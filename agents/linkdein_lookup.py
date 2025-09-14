import os
from langchain_core.prompts import PromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain_core.tools import Tool
from langchain.agents import (
    create_react_agent,
    AgentExecutor,
)
from langchain import hub
from tools.tools import get_profile_urls_tavily

load_dotenv()

GOOGLE_API = os.getenv("GOOGLE_API_KEY")

llm = ChatGoogleGenerativeAI(
    model = "gemini-2.5-flash",
    temperature =0,
    api_key = GOOGLE_API,
)




def lookup(name_of_person:str) ->str:
    """Tool for looking up at linkdein for urls"""
    template = """give the full name {name_of_person} I want you to get me a link of their Linkedin profile page.
     your answer should contain only a URL """
    
    prompt_template = PromptTemplate(
        template = template, input_variables=["name_of_person"]
    )

    tools_for_agent = [
        Tool(
            name="Crawl Google for Linkdein Profile page",
            func=get_profile_urls_tavily,
            description="useful for when you need to get the Linkdedin Page URL",
        )
    ]    

    react_prompt = hub.pull("hwchase17/react")
    agent = create_react_agent(llm=llm, tools = tools_for_agent, prompt=react_prompt)
    agent_executor = AgentExecutor(agent= agent, tools= tools_for_agent , verbose=True)

    result = agent_executor.invoke(
        input = {"input": prompt_template.format_prompt(name_of_person=name_of_person)}
    )

    linkdein_profile_url = result['output']
    return linkdein_profile_url

