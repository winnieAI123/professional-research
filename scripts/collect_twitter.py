"""
Twitter/X collection. Set SORSA_API_KEY for Sorsa or TWITTER_API_KEY for the legacy API.
Collects tweets by keyword search and specific KOL accounts.
"""

import time
import requests
from utils import get_api_key


SEARCH_URL = "https://api.twitterapi.io/twitter/tweet/advanced_search"


# ============================================================
# Tweet Search
# ============================================================

def search_tweets(
    query: str,
    total_count: int = 50,
    query_type: str = "Top",
) -> list:
    """
    Search tweets without forwarding keys between providers.
    
    Args:
        query: Twitter advanced search query
        total_count: Maximum number of tweets to return
        query_type: "Top" (most engaged) or "Latest"
    
    Returns:
        List of parsed tweet dicts
    """
    try:
        sorsa_key = get_api_key("SORSA_API_KEY")
    except EnvironmentError:
        sorsa_key = ""
    if not sorsa_key:
        headers = {"X-API-Key": get_api_key("TWITTER_API_KEY")}

    all_tweets = []
    cursor = ""
    seen_cursors = set()
    while len(all_tweets) < total_count:
        try:
            if sorsa_key:
                body = {"query": query, "order": "latest" if query_type.lower() == "latest" else "popular"}
                if cursor:
                    body["next_cursor"] = cursor
                resp = requests.post(
                    "https://api.sorsa.io/v3/search-tweets", headers={"ApiKey": sorsa_key},
                    json=body, timeout=30, allow_redirects=False,
                )
            else:
                resp = requests.get(
                    SEARCH_URL, headers=headers,
                    params={"query": query, "queryType": query_type, "cursor": cursor},
                    timeout=30,
                )
            resp.raise_for_status()
            data = resp.json()
            tweets = data.get("tweets") or []
            if not tweets:
                break
            for tweet in tweets:
                all_tweets.append(_parse_tweet(tweet))
            if len(all_tweets) >= total_count or (not sorsa_key and not data.get("has_next_page")):
                break
            cursor = data.get("next_cursor")
            if not cursor or cursor in seen_cursors:
                break
            seen_cursors.add(cursor)
            time.sleep(0.5)
        except Exception as e:
            print(f"  [Twitter Search Error] {e}")
            break
    
    return all_tweets[:total_count]


def _parse_tweet(tweet: dict) -> dict:
    """Parse raw tweet data into structured format."""
    author = tweet.get("author") or tweet.get("user") or {}
    text = tweet.get("text") or tweet.get("full_text", "")
    username = author.get("userName") or author.get("username", "")
    name = author.get("name") or author.get("display_name", "")
    date = tweet.get("createdAt") or tweet.get("created_at", "")
    url = tweet.get("url") or ""
    if not url and username and tweet.get("id"):
        url = f"https://x.com/{username}/status/{tweet['id']}"
    return {
        "url": url,
        # Content fields (both names for compatibility)
        "content": text,
        "text": text,
        # Engagement
        "views": tweet.get("viewCount", tweet.get("view_count")) or 0,
        "likes": tweet.get("likeCount", tweet.get("likes_count")) or 0,
        "retweets": tweet.get("retweetCount", tweet.get("retweet_count")) or 0,
        "replies": tweet.get("replyCount", tweet.get("reply_count")) or 0,
        # Author fields (both naming conventions)
        "author_username": username,
        "username": username,
        "author_name": name,
        "name": name,
        "followers": author.get("followers", author.get("followers_count")) or 0,
        "verified": author.get("isBlueVerified", author.get("verified", False)),
        # Date fields (both names)
        "date": date,
        "created_at": date,
        "source": "twitter",
    }


# ============================================================
# KOL-Specific Search
# ============================================================

def search_kol_tweets(
    kol_usernames: list,
    topic_query: str,
    tweets_per_kol: int = 10,
) -> list:
    """
    Search tweets from specific KOLs about a topic.
    
    Args:
        kol_usernames: List of Twitter usernames
        topic_query: Topic keywords to search for
        tweets_per_kol: Max tweets per KOL
    
    Returns:
        List of parsed tweets, sorted by engagement
    """
    all_tweets = []
    
    for username in kol_usernames:
        query = f"from:{username} {topic_query}"
        tweets = search_tweets(
            query=query,
            total_count=tweets_per_kol,
            query_type="Top",
        )
        all_tweets.extend(tweets)
        print(f"  [KOL] @{username} → {len(tweets)} tweets")
        time.sleep(1)
    
    # Sort by engagement (likes + retweets)
    all_tweets.sort(
        key=lambda x: x.get("likes", 0) + x.get("retweets", 0),
        reverse=True,
    )
    
    return all_tweets


def search_topic_tweets(
    topic_query: str,
    total_count: int = 30,
    min_likes: int = 0,
) -> list:
    """
    Search high-engagement tweets about a topic.
    
    Args:
        topic_query: English search keywords
        total_count: Max tweets to collect
        min_likes: Optional minimum likes filter (applied client-side)
    
    Returns:
        Filtered, sorted list of tweets
    """
    tweets = search_tweets(
        query=topic_query,
        total_count=total_count * 2,  # Over-collect to account for filtering
        query_type="Top",
    )
    
    if min_likes > 0:
        tweets = [t for t in tweets if t.get("likes", 0) >= min_likes]
    
    return tweets[:total_count]
