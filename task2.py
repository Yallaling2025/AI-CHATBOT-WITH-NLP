CODE:
# ============================
# AI Chatbot using NLTK (NLP)
# ============================

# Step 1: Import necessary libraries
import nltk
from nltk.chat.util import Chat, reflections

# Step 2: Download NLTK data (only needed once)
nltk.download('punkt')

# Step 3: Define patterns and responses using regular expressions
pairs = [
    [
        r"hi|hello|hey",
        ["Hello!", "Hi there!", "Hey! How can I help you today?"]
    ],
    [
        r"what is your name ?",
        ["I'm an AI chatbot created with NLTK."]
    ],
    [
        r"how are you ?",
        ["I'm doing well, thank you!", "I'm great! How about you?"]
    ],
    [
        r"what can you do ?",
        ["I can answer simple questions and show how a chatbot works using NLP."]
    ],
    [
        r"who (created|developed) you ?",
        ["I was created by a developer using Python and NLTK."]
    ],
    [
        r"(.*)(weather|temperature)(.*)",
        ["Sorry, I can't fetch real-time weather. Try asking Google :)"]
    ],
    [
        r"(.*)(your name)(.*)",
        ["My name is Chatbot. Nice to meet you!"]
    ],
    [
        r"(.*) (help|support) (.*)",
        ["Sure, I'm here to help! What do you need assistance with?"]
    ],
    [
        r"(.*)",
        ["I'm not sure I understand. Can you rephrase that?"]
    ]
]
