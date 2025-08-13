import os
from dotenv import load_dotenv
from langchain.chains import LLMChain
from langchain.prompts import PromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from prompts import TWEET_REVIEW_PROMPT
from twitt_genrate import generate_tweets
import json
from langchain.output_parsers import PydanticOutputParser
from type import TweetReviewResult

load_dotenv()
GOOGLE_API_KEY = os.getenv("API_KEY")

def review_tweets(tweet_list):
    tweet_list_str = json.dumps(tweet_list)
    
    prompt = PromptTemplate(
        input_variables=["tweet_list"],
        template=TWEET_REVIEW_PROMPT
    )
    
    output_parser = PydanticOutputParser(pydantic_object=TweetReviewResult)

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

    response = llm_chain.run({"tweet_list": tweet_list_str})
    print(response)
    parsed_response = output_parser.parse(response)
    print("Review Response:", response)
    return parsed_response