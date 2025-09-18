# Interest-Based Twitter Bot

A Twitter bot that posts content aligned with my interests in Python, JavaScript, biotech, OpenCV, and Golang.

## Setup

1. Install dependencies: `pip install -r requirements.txt`
2. Create a `.env` file with your Twitter API credentials:
BEARER_TOKEN=your_bearer_token_here
API_KEY=your_api_key_here
API_SECRET=your_api_secret_here
ACCESS_TOKEN=your_access_token_here
ACCESS_SECRET=your_access_secret_here
3. Run the bot: `python bot.py`

## Features

- Posts content related to my interest areas
- Engages with community in relevant topics
- Shares learning progress
- Maintains content vault for varied posts
- Respects Twitter API rate limits

## Interest Areas

- Python programming
- JavaScript and web development
- Biotechnology
- OpenCV and computer vision
- Golang development

## File Structure

- `bot.py` - Main bot code
- `config.py` - Configuration settings
- `content_vault.json` - Storage for tweet content
- `.env` - Environment variables (API keys)
- `requirements.txt` - Python dependencies