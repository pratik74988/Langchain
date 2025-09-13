from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
from langchain_ollama import ChatOllama
from langchain_core.output_parsers import StrOutputParser
from third_parties.linkdein import scrape_linkdein

if __name__ == '__main__':
    print("hello chain")
    
    linkdein_data = scrape_linkdein(profile_url="https://gist.githubusercontent.com/emarco177/859ec7d786b45d8e3e3f688c6c9139d8/raw/5eaf8e46dc29a98612c8fe0c774123a7a2ac4575/eden-marco-scrapin.json", mock= True)
    summary_template = """given the Linkdein Information {information} about a person I want you to create:
    1. A short Summary
    2. two interesting facts about them"""
    summary_prompt = PromptTemplate(input_variables=["information"], template=summary_template)
    llm = ChatOllama(model="llama3")
    
    chain = summary_prompt | llm | StrOutputParser()
    chain2 = summary_prompt | llm

    res = chain.invoke(input ={"information":linkdein_data})
   
    print(res)
    
