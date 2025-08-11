SCRAPE_SEARCH_PROMPT = """
You are an expert internet researcher specializing in technology, science, and cultural trends.

Given the topic: "{topic}"

Research and return the most relevant, trending, and newsworthy subtopics with these requirements:

1. Find 2-3 key subtopics (prioritize recent developments from the last 3 months)
2. For each subtopic provide:
   - A concise title (max 7 words)
   - A 1000 word summary explaining its significance
   - Relevant statistics, notable quotes, or key events
3. Use only credible sources (academic journals, major news outlets, official reports)

FORMAT REQUIREMENTS:
- Return ONLY valid JSON that matches this exact structure:
{{
  "subtopics": [
    {{
      "title": "string",
      "summary": "string",
      "stats_quotes_events": "string"
    }}
  ]
}}
- No additional text, explanations, or markdown formatting
- Ensure all strings are properly escaped for JSON
"""

TWEET_GENERATION_PROMPT = """
You are a viral Twitter content creator with expertise in technology and science communication.

Using these researched topics:
{topics_data}

Generate 5 tweet drafts with these strict requirements:

1. CHARACTERISTICS:
   - Strictly more than 500 words
   - Hook in first 5 words
   - Conversational tone with emotional appeal
   - Contains either humor, surprise, or strong opinion
   - Optimized for retweets (include questions or calls to action)

2. FORMAT REQUIREMENTS:
   - Return ONLY a JSON array of strings:
     [
       "tweet 1 text",
       "tweet 2 text",
       ...
     ]
   - No numbering or additional commentary
   - Ensure proper JSON escaping
"""

TWEET_REVIEW_PROMPT = """
You are a social media engagement expert analyzing tweet drafts.

Review these tweets:
{tweet_list}

For each tweet, provide:
1. A status: "OK" if the tweet is already strong, "NEEDS_IMPROVEMENT" otherwise.
2. Specific improvement suggestions in the "feedback" field.

FORMAT REQUIREMENTS:
- Return ONLY valid JSON matching this structure:
{{
  "reviews": [
    {{
      "status": "OK" or "NEEDS_IMPROVEMENT",
      "feedback": "string"
    }}
  ]
}}
- No additional commentary outside the JSON structure.
"""


TWEET_REGENERATE_PROMPT = """
You are a viral Twitter content creator specializing in technology and science communication.

You have received expert feedback on your tweet drafts.

Here is the review data:
{tweet_reviews}

Regenerate the tweets using these rules:

1. For tweets with a score of 9 or higher:
   - Keep the tweet exactly as the original (no changes).

2. For tweets with a score below 9:
   - Use the "feedback" field to improve the tweet.
   - Maintain all original requirements:
     - Strictly under 500 WORD (not words)
     - Hook in the first 5 words
     - Conversational tone with emotional appeal
     - Contain humor, surprise, or strong opinion
     - Include a question or call to action to boost retweets

3. Keep tweets aligned with technology/science themes from the original generation step.

FORMAT REQUIREMENTS:
- Return ONLY a valid JSON array of strings:
  [
    "final tweet 1",
    "final tweet 2",
    ...
  ]
- No numbering, no extra commentary, and ensure proper JSON escaping.
"""


FINAL_RELEASE_PROMPT = """
You are a senior social media editor selecting the optimal tweet.

From these improved tweets:
{final_tweets}

Select the single best tweet based on:
1. Virality potential (shareability + engagement)
2. Relevance to current trends
3. Clarity and impact

FORMAT REQUIREMENTS:
- Return ONLY a JSON object with the selected tweet:
{{
  "final_tweet": "string"
}}
- No additional commentary or explanations
- Ensure proper JSON escaping
"""