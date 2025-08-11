import sys
import os
from pathlib import Path
import requests
from bs4 import BeautifulSoup
import json
from datetime import datetime, timedelta
import argparse
from typing import Optional, Type
from pydantic import BaseModel, Field
from langchain.tools import BaseTool

project_root = Path(__file__).resolve().parent.parent  
sys.path.insert(0, str(project_root))

def fetch_article_content(url):
    """Fetch the main content of a news article from its URL"""
    try:
        # Validate and fix URL
        if not url.startswith(('http://', 'https://')):
            if url.startswith('/'):
                url = f"https://www.bing.com{url}"  
            else:
                return None 
        
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
        }
        
        
        if any(domain in url for domain in ['researchgate.net', 'linkedin.com', 'academia.edu']):
            return None
            
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        
       
        soup = BeautifulSoup(response.text, 'html.parser')
        
        
        selectors = [
            'article', 
            '.article-body',
            '.post-content',
            '.entry-content',
            'main',
            '[itemprop="articleBody"]',
            '.article__body'
        ]
        
        for selector in selectors:
            article = soup.select_one(selector)
            if article:
                # Clean up the content
                for element in article(['script', 'style', 'iframe', 'nav', 'footer']):
                    element.decompose()
                return ' '.join(article.get_text().split())
        
        # Fallback to body if no specific article content found
        return ' '.join(soup.get_text().split())
    except Exception as e:
        print(f"Error fetching article content: {e}")
        return None

def fetch_from_google(topic):
    """Fetch news content from Google News search without API"""
    try:
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
        }
        url = f"https://www.google.com/search?q={topic}&tbm=nws&tbs=qdr:m"
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        
        soup = BeautifulSoup(response.text, 'html.parser')
        results = []
            
        for item in soup.select('.SoaBEf')[:5]:  # Limit to 5 results
            title = item.select_one('.nDgy9d').text if item.select_one('.nDgy9d') else "No title"
            link = item.a['href'] if item.a else None
            
            if not link:
                continue
                
            # Get the actual article content
            content = fetch_article_content(link)
            if content:
                results.append({
                    'title': title,
                    'content': content[:20000]  # Limit content length
                })
            
        return results
    except Exception as e:
        print(f"Error fetching from Google: {e}")
        return []

def fetch_from_bing(topic):
    """Fetch news content from Bing News search"""
    try:
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
        }
        url = f"https://www.bing.com/news/search?q={topic}"
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        
        soup = BeautifulSoup(response.text, 'html.parser')
        results = []
        
        for item in soup.select('.news-card')[:5]:
            title = item.select_one('.title').text if item.select_one('.title') else "No title"
            link = item.a['href'] if item.a else None
            
            if not link:
                continue
                
            # Get the actual article content
            content = fetch_article_content(link)
            if content:
                results.append({
                    'title': title,
                    'content': content[:20000]  # Limit content length
                })
            
        return results
    except Exception as e:
        print(f"Error fetching from Bing: {e}")
        return []

def display_results(topic, results):
    """Display the results in a user-friendly format"""
    if not results:
        print(f"\nNo recent information found about '{topic}'.")
        return
    
    print(f"\nLatest information about '{topic}':")
    print("-" * 80)
    for idx, item in enumerate(results, 1):
        print(f"{idx}. {item['title']}")
        print("\nContent:")
        print(item['content'][:500] + "..." if len(item['content']) > 500 else item['content'])
        print("-" * 80)

class NewsSearchInput(BaseModel):
    """Input for the NewsSearchTool."""
    topic: str = Field(..., description="The topic or keyword to search for news articles")

class NewsSearchTool(BaseTool):
    name: str = "news_search"
    description: str = "Useful for finding latest news content without API keys"
    args_schema: Type[BaseModel] = NewsSearchInput

    def _run(self, topic: str) -> str:
        """Search for news content about a topic using web scraping"""
        try:
            # Try Google News first
            results = fetch_from_google(topic)
            
            # If no results, try Bing News
            if not results:
                results = fetch_from_bing(topic)
            
            if not results:
                return json.dumps({
                    "error": f"No recent information found about '{topic}'",
                    "suggestion": "Try different search terms"
                })
            
            # Format results for JSON output
            formatted = {
                "articles": [{
                    "title": item['title'],
                    "content": item['content']
                } for item in results]
            }
            return json.dumps(formatted)
            
        except Exception as e:
            return json.dumps({
                "error": f"Search failed: {str(e)}",
                "suggestion": "Check network connection"
            })

    def _arun(self, topic: str):
        """Async version not implemented."""
        raise NotImplementedError("Async operation not supported")

def main():
    parser = argparse.ArgumentParser(description='Fetch latest news content without API keys')
    parser.add_argument('topic', type=str, help='Topic to search for')
    args = parser.parse_args()
    
    topic = args.topic
    print(f"Searching for latest information about: {topic}")
    
    # Try Google first
    results = fetch_from_google(topic)
    
    # If no results, try Bing
    if not results:
        results = fetch_from_bing(topic)
    
    display_results(topic, results)

if __name__ == "__main__":
    main()