import tweepy
import time
import random
import json
import logging
from datetime import datetime
from apscheduler.schedulers.background import BackgroundScheduler
from apscheduler.triggers.cron import CronTrigger
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Set up logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler("bot.log"),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

# Configuration
INTERESTS = {
    "python": {
        "hashtags": ["#Python", "#Programming", "#Coding", "#100DaysOfCode"],
        "content": [
            "Python tip: Use list comprehensions for cleaner, more readable code!",
            "Just built a Python interpreter - such a great learning experience!",
            "What's your favorite Python library? Mine is requests for API interactions.",
            "Debugging Python code can be frustrating but so rewarding when you solve it!",
            "Learning about decorators in Python - such a powerful feature!",
            "Python's simplicity makes it perfect for beginners and experts alike.",
            "Working on a data analysis project with Pandas - so powerful for data manipulation!",
            "Just discovered a cool Python trick: you can use enumerate() to get index and value!",
            "What Python concept did you struggle with but eventually master?",
            "Building automation scripts with Python has saved me so much time!"
        ]
    },
    "javascript": {
        "hashtags": ["#JavaScript", "#WebDev", "#ReactJS", "#NodeJS"],
        "content": [
            "Working on a React e-commerce frontend - any UI/UX tips?",
            "Just solved a tricky LeetCode problem in JavaScript!",
            "What JavaScript framework are you learning right now?",
            "JavaScript's async/await makes asynchronous code so much cleaner!",
            "Working with React hooks has changed how I build components.",
            "What's the most interesting JavaScript project you've built recently?",
            "Just learned about the Virtual DOM in React - fascinating optimization!",
            "JavaScript tip: Remember to use === instead of == for strict equality!",
            "What's your favorite ES6+ feature? I'm loving arrow functions.",
            "Building responsive layouts with CSS Grid and Flexbox!"
        ]
    },
    "biotech": {
        "hashtags": ["#Biotech", "#Science", "#Innovation", "#Bioinformatics"],
        "content": [
            "Fascinated by the intersection of technology and biology!",
            "Planning a biotech lab inventory system with Node.js + React + MongoDB",
            "What biotech innovations are you most excited about?",
            "The future of healthcare is at the intersection of biology and technology",
            "How is AI transforming biotechnology research?",
            "Bioinformatics combines my love for coding and biology!",
            "What biotech startup is doing the most innovative work?",
            "The potential of mRNA technology beyond vaccines is incredible!",
            "Learning about computational biology - algorithms for biological systems!",
            "The ethics of genetic engineering is an important conversation!"
        ]
    },
    "opencv": {
        "hashtags": ["#OpenCV", "#ComputerVision", "#AI", "#MachineLearning"],
        "content": [
            "Working on document scanner with OpenCV - edge detection is magical!",
            "Face detection with OpenCV was such a fun project to build!",
            "Computer vision is changing how we interact with technology!",
            "What computer vision projects are you working on?",
            "Just learned about different edge detection algorithms in OpenCV!",
            "How is computer vision being used in real-world applications?",
            "Working on improving my document scanner's accuracy!",
            "The math behind computer vision algorithms is complex but satisfying!",
            "What's the most impressive computer vision application you've seen?",
            "From medical imaging to autonomous vehicles - CV is transforming industries!"
        ]
    },
    "golang": {
        "hashtags": ["#Golang", "#Go", "#Backend", "#WebDev"],
        "content": [
            "Built a simple Go server and chat app - loving the concurrency model!",
            "What are the advantages of Go for backend development?",
            "Go's simplicity makes it great for building efficient servers!",
            "Comparing Go vs Node.js for backend development!",
            "Learning Go's unique approach to error handling!",
            "What's your favorite feature of Go?",
            "Building REST APIs with Go is straightforward and performant!",
            "How does Go's performance compare to other backend languages?",
            "Go's static typing and compilation catch errors early!",
            "The Go community is focused on practical, production-ready code!"
        ]
    }
}

class InterestTwitterBot:
    def __init__(self):
        # Initialize API client
        self.client = tweepy.Client(
            bearer_token=os.getenv("BEARER_TOKEN"),
            consumer_key=os.getenv("API_KEY"),
            consumer_secret=os.getenv("API_SECRET"),
            access_token=os.getenv("ACCESS_TOKEN"),
            access_token_secret=os.getenv("ACCESS_SECRET")
        )
        
        # For media uploads
        self.auth = tweepy.OAuth1UserHandler(
            os.getenv("API_KEY"),
            os.getenv("API_SECRET"),
            os.getenv("ACCESS_TOKEN"),
            os.getenv("ACCESS_SECRET")
        )
        self.api = tweepy.API(self.auth)
        
        # Initialize counters
        self.post_count = 0
        self.monthly_limit = 500
        self.engagement_count = 0
        self.daily_engagement_limit = 10
        
        # Track if first actions are done
        self.first_post_done = False
        self.first_engagement_done = False
        
        # Initialize scheduler
        self.scheduler = BackgroundScheduler()
        
        # Initialize content vault
        self.content_vault = self.load_content_vault()
        
        logger.info("Interest-based Twitter Bot initialized!")
    
    def load_content_vault(self):
        """Load or create content vault"""
        try:
            with open('content_vault.json', 'r') as f:
                return json.load(f)
        except FileNotFoundError:
            # Initialize with basic content
            vault = {
                "tweets": [],
                "last_added": datetime.now().isoformat(),
                "usage_count": 0
            }
            # Add some initial content based on interests
            for category, data in INTERESTS.items():
                for content in data["content"]:
                    hashtag = random.choice(data["hashtags"])
                    vault["tweets"].append(f"{content} {hashtag}")
            
            with open('content_vault.json', 'w') as f:
                json.dump(vault, f, indent=2)
            return vault
    
    def save_content_vault(self):
        """Save content vault to file"""
        with open('content_vault.json', 'w') as f:
            json.dump(self.content_vault, f, indent=2)
    
    def generate_new_content(self):
        """Generate new content based on interests"""
        logger.info("Generating new content...")
        new_content = []
        
        for category, data in INTERESTS.items():
            # Create new variations of content
            if category == "python":
                tips = [
                    "Python's range() function is more powerful than you might think!",
                    "Using virtual environments in Python projects is a must!",
                    f"Just discovered a cool Python trick: {random.choice(['walrus operator', 'f-strings', 'context managers'])}",
                    "What's your favorite Python data structure and why?",
                    "Python's documentation is incredibly thorough!",
                    "Working with Python classes and OOP principles!",
                    "Just implemented my first decorator in Python!"
                ]
                new_content.append(random.choice(tips) + " " + random.choice(data["hashtags"]))
            
            elif category == "javascript":
                tips = [
                    "JavaScript's async/await makes asynchronous code much cleaner!",
                    "Working with React hooks has changed how I build components!",
                    "What JavaScript concept did you recently master?",
                    f"Just learned about {random.choice(['closures', 'promises', 'the event loop'])}!",
                    "JavaScript's flexibility is both a blessing and a curse!",
                    "TypeScript is growing on me - the type safety is worth it!",
                    "Just built my first custom React hook!"
                ]
                new_content.append(random.choice(tips) + " " + random.choice(data["hashtags"]))
            
            elif category == "biotech":
                topics = [
                    "The future of personalized medicine is looking bright!",
                    "How is AI transforming biotechnology research?",
                    "CRISPR technology continues to amaze me with its potential!",
                    "What biotech startup is doing the most innovative work?",
                    "The intersection of biology and computation is creating new fields!",
                    "Bioinformatics is such a fascinating field!",
                    "The ethics of genetic engineering is important!"
                ]
                new_content.append(random.choice(topics) + " " + random.choice(data["hashtags"]))
            
            elif category == "opencv":
                topics = [
                    "Edge detection algorithms in OpenCV are fascinating!",
                    "Working on improving my document scanner's accuracy!",
                    "How is computer vision being used in real-world applications?",
                    "Face detection was just the beginning!",
                    "The math behind image processing algorithms is complex!",
                    "Just implemented my first image filter in OpenCV!",
                    "Computer vision projects are great for learning!"
                ]
                new_content.append(random.choice(topics) + " " + random.choice(data["hashtags"]))
            
            elif category == "golang":
                topics = [
                    "Go's goroutines make concurrent programming much easier!",
                    "What are the best practices for error handling in Go?",
                    "Building REST APIs with Go is straightforward!",
                    "How does Go's performance compare to other languages?",
                    "Go's simplicity makes it perfect for microservices!",
                    "Just built a CLI tool in Go!",
                    "Go's static typing catches errors early!"
                ]
                new_content.append(random.choice(topics) + " " + random.choice(data["hashtags"]))
        
        # Add to vault
        self.content_vault["tweets"].extend(new_content)
        self.content_vault["last_added"] = datetime.now().isoformat()
        self.save_content_vault()
        
        logger.info(f"Added {len(new_content)} new tweets to vault")
        return new_content
    
    def safe_tweet(self, text):
        """Safely post a tweet with error handling"""
        if self.post_count >= self.monthly_limit:
            logger.warning("Monthly tweet limit reached!")
            return None
        
        try:
            # Add small delay to avoid rate limiting
            time.sleep(random.uniform(2, 5))
            
            response = self.client.create_tweet(text=text)
            self.post_count += 1
            logger.info(f"Tweet posted! ({self.post_count}/{self.monthly_limit} this month)")
            logger.info(f"Posted: {text}")
            return response
        except Exception as e:
            logger.error(f"Error posting tweet: {e}")
            return None
    
    def post_from_vault(self):
        """Post content from the vault"""
        if not self.content_vault["tweets"]:
            logger.info("Vault is empty, generating new content...")
            self.generate_new_content()
        
        # Select and post a tweet
        tweet = random.choice(self.content_vault["tweets"])
        self.safe_tweet(tweet)
        
        # Update vault usage
        self.content_vault["usage_count"] += 1
        self.save_content_vault()
        
        # Generate new content if vault is getting low
        if len(self.content_vault["tweets"]) < 10 or self.content_vault["usage_count"] % 20 == 0:
            self.generate_new_content()
    
    def engage_with_community(self):
        """Engage with other users in your interest areas"""
        if self.engagement_count >= self.daily_engagement_limit:
            logger.info("Daily engagement limit reached")
            return
            
        logger.info("Engaging with community...")
        
        # Select an interest area to focus on
        interest = random.choice(list(INTERESTS.keys()))
        query = random.choice(INTERESTS[interest]["hashtags"])
        
        try:
            # Search for recent tweets in this interest area
            tweets = self.client.search_recent_tweets(
                query=query,
                max_results=5,
                tweet_fields=['author_id', 'created_at', 'public_metrics']
            )
            
            if tweets and tweets.data:
                # Select a popular tweet to engage with
                tweet = random.choice(tweets.data)
                
                # Decide on engagement type
                action = random.choice(["like", "retweet", "reply"])
                
                if action == "like" and self.post_count < self.monthly_limit:
                    self.client.like(tweet.id, self.client.get_me().data.id)
                    self.engagement_count += 1
                    logger.info(f"Liked tweet about {interest}")
                
                elif action == "retweet" and self.post_count < self.monthly_limit:
                    self.client.retweet(tweet.id, self.client.get_me().data.id)
                    self.engagement_count += 1
                    self.post_count += 1
                    logger.info(f"Retweeted content about {interest}")
                
                elif action == "reply" and self.post_count < self.monthly_limit:
                    replies = [
                        "Great point! I've been thinking about this too.",
                        "Interesting perspective! Have you considered alternative approaches?",
                        "Thanks for sharing this! What resources would you recommend?",
                        "This aligns with my experience working on similar projects.",
                        "I appreciate this insight! It's given me a new perspective.",
                        "Well said! This is an important discussion in our community.",
                        "Thanks for posting this - it's inspired me to research further!"
                    ]
                    reply = random.choice(replies)
                    self.safe_tweet(reply)
                    self.engagement_count += 1
                    logger.info(f"Replied to tweet about {interest}")
            
        except Exception as e:
            logger.error(f"Error engaging with community: {e}")
    
    def share_learning_progress(self):
        """Share your learning journey"""
        logger.info("Sharing learning progress...")
        
        topics = [
            "Just learned about {topic} - it's fascinating how it works!",
            "Working on my {project} project - any tips or resources?",
            "Struggling with {concept} but making progress!",
            "What's the most challenging {topic} concept you've mastered?",
            "Just built my first {project_type} - so rewarding to see it work!",
            "Currently studying {topic} - any recommended learning resources?",
            "Breakthrough moment with {concept} - finally understanding how it works!"
        ]
        
        # Select a random interest area
        interest = random.choice(list(INTERESTS.keys()))
        
        # Create a tweet about learning in this area
        tweet_template = random.choice(topics)
        
        if interest == "python":
            tweet = tweet_template.format(
                topic=random.choice(["decorators", "list comprehensions", "generators"]),
                project=random.choice(["Python interpreter", "data analysis tool", "automation script"]),
                concept=random.choice(["async programming", "metaclasses", "multiprocessing"]),
                project_type=random.choice(["CLI application", "web scraper", "data visualization"])
            ) + " " + random.choice(INTERESTS[interest]["hashtags"])
        
        elif interest == "javascript":
            tweet = tweet_template.format(
                topic=random.choice(["React hooks", "async/await", "closures"]),
                project=random.choice(["e-commerce frontend", "React component library", "web app"]),
                concept=random.choice(["prototypal inheritance", "hoisting", "this keyword"]),
                project_type=random.choice(["React application", "Node.js server", "interactive UI"])
            ) + " " + random.choice(INTERESTS[interest]["hashtags"])
        
        elif interest == "biotech":
            tweet = tweet_template.format(
                topic=random.choice(["CRISPR technology", "personalized medicine", "bioinformatics"]),
                project=random.choice(["lab inventory system", "biotech research tool", "healthcare app"]),
                concept=random.choice(["genetic sequencing", "drug discovery process", "clinical trials"]),
                project_type=random.choice(["biotech application", "research tool", "healthcare solution"])
            ) + " " + random.choice(INTERESTS[interest]["hashtags"])
        
        elif interest == "opencv":
            tweet = tweet_template.format(
                topic=random.choice(["edge detection", "image segmentation", "object recognition"]),
                project=random.choice(["document scanner", "face detection system", "image processor"]),
                concept=random.choice(["feature extraction", "image filtering", "morphological operations"]),
                project_type=random.choice(["computer vision application", "image processing tool", "AI prototype"])
            ) + " " + random.choice(INTERESTS[interest]["hashtags"])
        
        elif interest == "golang":
            tweet = tweet_template.format(
                topic=random.choice(["goroutines", "channels", "interfaces"]),
                project=random.choice(["chat server", "API backend", "CLI tool"]),
                concept=random.choice(["concurrency patterns", "memory management", "error handling"]),
                project_type=random.choice(["Go application", "backend service", "concurrent system"])
            ) + " " + random.choice(INTERESTS[interest]["hashtags"])
        
        self.safe_tweet(tweet)
    
    def setup_scheduler(self):
        """Set up scheduled tasks"""
        # Post content 2-3 times per day at random times (9AM-8PM)
        for _ in range(random.randint(2, 3)):
            hour = random.randint(9, 20)
            minute = random.randint(0, 59)
            self.scheduler.add_job(
                self.post_from_vault,
                CronTrigger(hour=hour, minute=minute),
                id=f"post_{hour}_{minute}"
            )
        
        # Engage with community once per day
        hour = random.randint(10, 18)
        minute = random.randint(0, 59)
        self.scheduler.add_job(
            self.engage_with_community,
            CronTrigger(hour=hour, minute=minute),
            id="engage_community"
        )
        
        # Share learning progress every few days (30% chance daily)
        if random.random() < 0.3:
            hour = random.randint(9, 19)
            minute = random.randint(0, 59)
            self.scheduler.add_job(
                self.share_learning_progress,
                CronTrigger(hour=hour, minute=minute),
                id="share_progress"
            )
        
        # Generate new content weekly
        self.scheduler.add_job(
            self.generate_new_content,
            CronTrigger(day_of_week="sun", hour=3, minute=0),
            id="generate_content"
        )
        
        # Reset daily engagement counter at midnight
        self.scheduler.add_job(
            self.reset_engagement_count,
            CronTrigger(hour=0, minute=0),
            id="reset_engagement"
        )
    
    def reset_engagement_count(self):
        """Reset daily engagement counter"""
        self.engagement_count = 0
        logger.info("Daily engagement counter reset")
    
    def perform_first_actions(self):
        """Perform immediate first post and engagement"""
        logger.info("Performing initial actions...")
        
        # First post
        if not self.first_post_done:
            logger.info("Making first post immediately...")
            self.post_from_vault()
            self.first_post_done = True
            time.sleep(5)  # Short delay between actions
        
        # First engagement
        if not self.first_engagement_done:
            logger.info("Making first engagement immediately...")
            self.engage_with_community()
            self.first_engagement_done = True
    
    def start(self):
        """Start the bot"""
        logger.info("Starting Interest-Based Twitter Bot...")
        
        # Perform immediate first actions
        self.perform_first_actions()
        
        # Set up scheduled tasks for future actions
        self.setup_scheduler()
        self.scheduler.start()
        
        logger.info("Scheduler started. Future actions will be performed at scheduled times.")
        
        # Keep the script running
        try:
            while True:
                time.sleep(1)
        except (KeyboardInterrupt, SystemExit):
            self.scheduler.shutdown()
            logger.info("Bot stopped.")

if __name__ == "__main__":
    bot = InterestTwitterBot()
    bot.start()