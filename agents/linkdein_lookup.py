import os
from langchain_core.prompts import PromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain_core.tools import Tool
from langchain.agents import (
    create_react_agent,
    AgentExecutor,
)
from langchainhub import hub
load_dotenv()

GOOGLE_API = os.getenv("GOOGLE_API_KEY")

llm = ChatGoogleGenerativeAI(
    model = "gemini-2.5-flash",
    temperature =0,
    api_key = GOOGLE_API,
)




def lookup(name:str) ->str:
    template = """give the full name {name_of_person} I want you to get me a link of their Linkedin profile page.
     your answer should contain only a URL """
    
    prompt_template = PromptTemplate(
        template = template, input_variables=["name_of_person"]
    )

    tools_for_agent = [
        Tool(
            name="Crawl Google for Linkdein Profile page",
            func="",
            description="useful for when you need to get the Linkdedin Page URL",
        )
    ]