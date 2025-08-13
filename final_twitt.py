import os
from dotenv import load_dotenv
from langchain.chains import LLMChain
from langchain.prompts import PromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from news_scrap import news_store
from prompts import FINAL_RELEASE_PROMPT
load_dotenv()
from langchain.output_parsers import PydanticOutputParser

from type import FinalReleaseResult
GOOGLE_API_KEY = os.getenv("API_KEY")

def final_twit(final_twit):
    prompt = PromptTemplate(
        input_variables=["final_twit"],
        template=FINAL_RELEASE_PROMPT
    )
    output_parser = PydanticOutputParser(pydantic_object=FinalReleaseResult)

    llm = ChatGoogleGenerativeAI(
        model="models/gemini-2.0-flash",
        google_api_key=GOOGLE_API_KEY,
        temperature=0.2,
        max_output_tokens=10000,
        output_parser=output_parser
    )
    llm_chain = LLMChain(
        llm=llm,
        prompt=prompt,
        verbose=True,
    )
    response = llm_chain.run({"final_twit":final_twit})
    return response