import os
from dotenv import load_dotenv

load_dotenv()

# Twitter API Configuration
TWITTER_CONFIG = {
    "bearer_token": os.getenv("BEARER_TOKEN"),
    "consumer_key": os.getenv("API_KEY"),
    "consumer_secret": os.getenv("API_SECRET"),
    "access_token": os.getenv("ACCESS_TOKEN"),
    "access_token_secret": os.getenv("ACCESS_SECRET")
}

# Bot Behavior Configuration
INTERESTS = {
    "python": {
        "hashtags": ["#Python", "#Programming", "#Coding", "#100DaysOfCode"],
        "content": [
            "Python tip: Use list comprehensions for cleaner, more readable code!",
            "Just built a Python interpreter - such a great learning experience for understanding how languages work!",
            "What's your favorite Python library and why? Mine is requests for API interactions.",
            "Debugging Python code can be frustrating but so rewarding when you finally solve that tricky bug!",
            "Learning about decorators in Python - such a powerful feature for modifying function behavior.",
            "Python's simplicity and readability make it perfect for beginners and experts alike.",
            "Working on a data analysis project with Pandas - what's your go-to data visualization library?",
            "Just discovered a cool Python trick: you can use enumerate() to get both index and value in loops!",
            "What Python concept did you struggle with but eventually master? For me it was generators.",
            "Building automation scripts with Python has saved me so much time on repetitive tasks!"
        ]
    },
    "javascript": {
        "hashtags": ["#JavaScript", "#WebDev", "#ReactJS", "#NodeJS"],
        "content": [
            "Working on a React e-commerce frontend - any UI/UX tips for better shopping experiences?",
            "Just solved a tricky LeetCode problem in JavaScript! Practice really does make progress.",
            "What JavaScript framework are you learning right now? I'm diving deeper into React.",
            "JavaScript's async/await makes asynchronous code so much cleaner than callback hell!",
            "Working with React hooks has completely changed how I build components - so much more efficient.",
            "What's the most interesting JavaScript project you've built recently?",
            "Just learned about the Virtual DOM in React - fascinating how it optimizes rendering performance.",
            "JavaScript tip: Remember to use === instead of == for strict equality comparisons!",
            "What's your favorite ES6+ feature? I'm loving arrow functions and template literals.",
            "Building responsive layouts with CSS Grid and Flexbox - what's your approach?"
        ]
    },
    "biotech": {
        "hashtags": ["#Biotech", "#Science", "#Innovation", "#Bioinformatics"],
        "content": [
            "Fascinated by the intersection of technology and biology! The future of medicine is digital.",
            "Planning a biotech lab inventory system with Node.js + React + MongoDB - any architecture tips?",
            "What biotech innovations are you most excited about? CRISPR gene editing blows my mind!",
            "The future of healthcare is at the intersection of biology and technology - precision medicine is coming.",
            "How is AI transforming biotechnology research? From drug discovery to diagnostic tools.",
            "Bioinformatics combines my love for coding and biology - analyzing genetic data with Python!",
            "What biotech startup is doing the most innovative work right now?",
            "The potential of mRNA technology beyond vaccines is incredible - cancer treatments, protein replacement...",
            "Learning about computational biology - using algorithms to understand biological systems.",
            "The ethics of genetic engineering is such an important conversation we need to have as a society."
        ]
    },
    "opencv": {
        "hashtags": ["#OpenCV", "#ComputerVision", "#AI", "#MachineLearning"],
        "content": [
            "Working on document scanner with OpenCV - edge detection algorithms are magical!",
            "Face detection with OpenCV was such a fun project to build - now exploring facial recognition.",
            "Computer vision is changing how we interact with technology - from AR filters to self-driving cars.",
            "What computer vision projects are you working on? I'm fascinated by image segmentation.",
            "Just learned about different edge detection algorithms in OpenCV - Canny, Sobel, Laplacian.",
            "How is computer vision being used in real-world applications beyond social media filters?",
            "Working on improving my document scanner's accuracy - perspective transformation is tricky!",
            "The math behind computer vision algorithms is complex but so satisfying to understand.",
            "What's the most impressive computer vision application you've seen recently?",
            "From medical imaging to autonomous vehicles - computer vision is transforming industries!"
        ]
    },
    "golang": {
        "hashtags": ["#Golang", "#Go", "#Backend", "#WebDev"],
        "content": [
            "Built a simple Go server and chat app - loving the concurrency model with goroutines!",
            "What are the advantages of Go for backend development? The performance is impressive.",
            "Go's simplicity makes it great for building efficient, maintainable servers.",
            "Comparing Go vs Node.js for backend development - both have their strengths.",
            "Learning Go's unique approach to error handling - explicit error returns.",
            "What's your favorite feature of Go? I appreciate the built-in testing framework.",
            "Building REST APIs with Go is straightforward and the performance is excellent.",
            "How does Go's performance compare to other backend languages in your experience?",
            "Go's static typing and compilation catch errors early - great for large codebases.",
            "The Go community seems really focused on practical, production-ready code - love that ethos."
        ]
    }
}

# Posting Schedule
POSTING_SCHEDULE = {
    "min_daily_posts": 2,
    "max_daily_posts": 3,
    "active_hours": [9, 10, 11, 14, 15, 16, 17, 18, 19, 20]  # 9AM-8PM
}

# Engagement Settings
ENGAGEMENT_SETTINGS = {
    "daily_engagement_limit": 10,
    "search_queries": [
        "#Python", "#JavaScript", "#ReactJS", "#Biotech", 
        "#OpenCV", "#ComputerVision", "#Golang", "#Programming"
    ]
}