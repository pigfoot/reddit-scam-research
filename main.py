import praw
import logging
from datetime import datetime

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

SUBREDDITS = ["Scams", "fraud", "cybersecurity"]
SCAM_KEYWORDS = [
    "phishing", "impersonation", "giveaway", "pig butchering",
    "romance scam", "crypto scam", "investment fraud"
]

def init_reddit():
    return praw.Reddit(
        client_id="YOUR_CLIENT_ID",
        client_secret="YOUR_CLIENT_SECRET",
        user_agent="scam-research-bot/0.1 by pigfoot"
    )

def fetch_posts(reddit, subreddit_name, limit=100):
    subreddit = reddit.subreddit(subreddit_name)
    posts = []
    for post in subreddit.new(limit=limit):
        posts.append({
            "id": post.id,
            "title": post.title,
            "body": post.selftext,
            "created_utc": datetime.utcfromtimestamp(post.created_utc),
            "score": post.score,
            "url": post.url
        })
    return posts

def contains_keywords(text, keywords):
    text_lower = text.lower()
    return any(kw in text_lower for kw in keywords)

def analyze(posts):
    flagged = [
        p for p in posts
        if contains_keywords(p["title"] + " " + p["body"], SCAM_KEYWORDS)
    ]
    logger.info(f"Flagged {len(flagged)}/{len(posts)} posts")
    return flagged

def main():
    reddit = init_reddit()
    for sub in SUBREDDITS:
        logger.info(f"Fetching from r/{sub}")
        posts = fetch_posts(reddit, sub)
        flagged = analyze(posts)
        # TODO: store results for offline analysis

if __name__ == "__main__":
    main()
