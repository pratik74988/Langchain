from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
from langchain_ollama import ChatOllama # type: ignore
from langchain_core.output_parsers import StrOutputParser

from third_parties.linkdein import scrape_linkdein
from agents.linkdein_lookup import lookup
import os
from dotenv import load_dotenv
from output_parser import summary_parser, Summary

def ice_break_with(name:str) ->tuple[Summary, str]:
    linkdein_username = lookup(name_of_person=name)
    linkdein_data = scrape_linkdein(profile_url=linkdein_username, mock=True)
    summary_template = """given the Linkdein Information {information} about a person I want you to create:
    1. A short Summary
    2. two interesting facts about them
    3. Search Result
    \n{format_instructions}
    """
    summary_prompt = PromptTemplate(
        input_variables=["information"],
        template=summary_template,
        partial_variables={"format_instructions":summary_parser.get_format_instructions()},
        )
    llm = ChatOllama(model="llama3")
    
    chain = summary_prompt | llm | summary_parser
    res:Summary = chain.invoke(input ={"information":linkdein_data})

    return res, linkdein_data.get("photoUrl")
    
    

if __name__ == '__main__':
    print("Ice Breaker Enter")
    load_dotenv()
    print("Ice Breaker Enter")
    ice_break_with(name="Pratik Ingle DYPIEMR")  


