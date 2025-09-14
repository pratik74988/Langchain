from typing import List, Dict, Any
from langchain_core.output_parsers import PydanticOutputParser
from pydantic import BaseModel, Field

class Summary(BaseModel):
    summary: str = Field(description="summary")
    facts: List[str] = Field(description="interesting facts about them")
    Search_result:str = Field(description="Search Result")

    def to_dict(self) ->Dict [str, Any]:
        return {"summary": self.summary, "facts": self.facts, "Search Result":self.Search_result}
    

summary_parser = PydanticOutputParser(pydantic_object=Summary)
