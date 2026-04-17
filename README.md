# Reddit Scam Research Bot

A proof-of-concept tool for collecting and analyzing scam-related content
on Reddit, developed as part of independent cybersecurity threat research.

## Overview

This project uses the Reddit Data API (read-only) to monitor and analyze
posts and comments in scam-related subreddits. The goal is to identify
emerging scam patterns, track how fraudulent content spreads, and generate
actionable threat intelligence for the security research community.

## Use Case

- Monitor subreddits such as r/Scams, r/fraud, and r/cybersecurity
- Search for keywords associated with known scam types:
  - Phishing and credential harvesting
  - Impersonation scams
  - Fake giveaways and investment fraud
  - Pig butchering / romance scams
- Collect post metadata (title, body, timestamp) for offline corpus analysis

## Technical Scope

- **Access type**: Read-only (no posting, voting, or user interaction)
- **API endpoints used**:
  - `GET /r/{subreddit}/new`
  - `GET /r/{subreddit}/search`
  - `GET /comments/{article}`
- **Rate limiting**: Fully compliant with Reddit API rate limits (OAuth2,
  max 100 requests/minute)
- **Authentication**: OAuth2 with script-type credentials

## Data Handling

- All collected data is stored locally for internal research analysis only
- No personally identifiable information (PII) is retained or published
- Data is not shared with third parties or used for commercial purposes
- Retention period: 90 days maximum, then purged

## Status

Proof-of-concept phase. Not yet in production.

## Author

Independent security researcher focused on online fraud and scam detection.
