import os
from dotenv import load_dotenv
from langchain_community.vectorstores import Chroma
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain.schema import Document
from scrap import fetch_from_bing, fetch_from_google

load_dotenv()
GOOGLE_API_KEY = os.getenv("API_KEY")

embeddings = GoogleGenerativeAIEmbeddings(
    model="models/gemini-embedding-001",
    google_api_key=GOOGLE_API_KEY,
)

def news_store(topic: str):
    try:
      
        bing_results = fetch_from_bing(topic)
        google_results = fetch_from_google(topic)
        
       
        docs = []
        
       
        if bing_results:
            for result in bing_results:
                if 'content' in result and result['content']:
                    docs.append(Document(
                        page_content=result['content'],
                        metadata={"source": "Bing", "title": result.get('title', '')}
                    ))
                    print(f"Added Bing result: {result.get('title', 'No title')}")
                    print(f"Content length: {len(result['content'])} characters")

        
    
        if google_results:
            for result in google_results:
                if 'content' in result and result['content']:
                    docs.append(Document(
                        page_content=result['content'],
                        metadata={"source": "Google", "title": result.get('title', '')}
                    ))
                    print(f"Added Google result: {result.get('title', 'No title')}")
                    print(f"Content length: {len(result['content'])} characters")
        
        if not docs:
            print("No valid documents found to store.")
            return None
            
       
        vectorstore = Chroma.from_documents(
            documents=docs,
            embedding=embeddings,
            persist_directory="vector_store",
            collection_name="news_collection"                       
        )
        
        print(f"Vector store created successfully with {len(docs)} documents.")
        return vectorstore
        
    except Exception as e:
        print(f"Error creating vector store: {e}")
        return None


news_store("Highway Infrastructure IPO")