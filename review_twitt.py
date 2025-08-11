import os
from dotenv import load_dotenv
from langchain.chains import LLMChain
from langchain.prompts import PromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from prompts import TWEET_REVIEW_PROMPT
from twitt_genrate import generate_tweets
import json

load_dotenv()
GOOGLE_API_KEY = os.getenv("API_KEY")

def review_tweets(tweet_list):
    # Convert the tweet list to a JSON string for the prompt
    tweet_list_str = json.dumps(tweet_list)
    
    prompt = PromptTemplate(
        input_variables=["tweet_list"],
        template=TWEET_REVIEW_PROMPT
    )
    
    llm = ChatGoogleGenerativeAI(
        model="models/gemini-2.0-flash",
        google_api_key=GOOGLE_API_KEY,
        temperature=0.2,
        max_output_tokens=10000,
    )
    
    llm_chain = LLMChain(
        llm=llm,
        prompt=prompt,
        verbose=True,
    )

    response = llm_chain.run({"tweet_list": tweet_list_str})
    print("Review Response:", response)
    return response

tweets = generate_tweets("Highway Infrastructure IPO")
if tweets:
    result = review_tweets(tweets)
    print(result)
else:
    print("No tweets were generated.")