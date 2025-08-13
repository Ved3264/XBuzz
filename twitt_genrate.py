import os
from dotenv import load_dotenv
from langchain.prompts import PromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.chains import LLMChain
from news_scrap import news_store
from prompts import TWEET_GENERATION_PROMPT
import json
from langchain.output_parsers import PydanticOutputParser
from type import TweetGenerationResult

load_dotenv()
GOOGLE_API_KEY = os.getenv("API_KEY")

def generate_tweets(topics_data):
    tweet_prompt = PromptTemplate(
        input_variables=["topics_data"],
        template=TWEET_GENERATION_PROMPT
    )

    output_parser = PydanticOutputParser(pydantic_object=TweetGenerationResult)
    vector_store = news_store(topics_data)
    if not vector_store:
        raise ValueError("No relevant data found for the provided topics.")
    retriever = vector_store.as_retriever(search_kwargs={"k": 3})
    docs = retriever.get_relevant_documents(topics_data)
    combined_content = "\n\n".join([doc.page_content for doc in docs])

    llm = ChatGoogleGenerativeAI(
        model="models/gemini-2.0-flash",
        google_api_key=GOOGLE_API_KEY,
        temperature=0.2,
        max_output_tokens=10000,
        output_parser=output_parser
    )
    
    tweet_chain = LLMChain(
        llm=llm,
        prompt=tweet_prompt,
        verbose=True
    )

    response = tweet_chain.run({"topics_data": combined_content})
    # print("Generated Tweets:", response)
    return response