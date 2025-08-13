from typing import List, Literal
from pydantic import BaseModel

# ---------- SCRAPE_SEARCH_PROMPT ----------
class Subtopic(BaseModel):
    title: str
    summary: str
    stats_quotes_events: str

class ScrapeSearchResult(BaseModel):
    subtopics: List[Subtopic]


# ---------- TWEET_GENERATION_PROMPT ----------
class TweetGenerationResult(BaseModel):
    tweets: List[str]  # exactly 5 items ideally


# ---------- TWEET_REVIEW_PROMPT ----------
class TweetReviewItem(BaseModel):
    status: Literal["OK", "NEEDS_IMPROVEMENT"]
    feedback: str
    

class TweetReviewResult(BaseModel):
    reviews: List[TweetReviewItem]
    tweets: List[str]


# ---------- FINAL_RELEASE_PROMPT ----------
class FinalReleaseResult(BaseModel):
    final_tweets: List[str]
