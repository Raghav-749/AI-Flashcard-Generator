import os
import datetime
from dotenv import load_dotenv
from pymongo import MongoClient
from pymongo.errors import ConnectionFailure, ConfigurationError

# Load environment variables from the .env file
load_dotenv()

# Retrieve the MongoDB URI connection string from environment variables
MONGO_URI = os.getenv("MONGO_URI")

if not MONGO_URI:
    raise ValueError(
        "MONGO_URI environment variable not found. "
        "Please check that you have created a .env file containing MONGO_URI."
    )

try:
    # Establish connection to MongoDB Atlas
    client = MongoClient(MONGO_URI)
    client.admin.command('ping')
    db = client["study_assistant"]
    flashcards_collection = db["flashcards"]
except (ConnectionFailure, ConfigurationError) as e:
    print(f"❌ Connection to MongoDB Atlas failed: {e}")
    raise e

def save_flashcard(topic: str, question: str, answer: str) -> str:
    """
    Inserts a single flashcard document into the collection.
    """
    flashcard_document = {
        "topic": topic.strip().title(),
        "question": question.strip(),
        "answer": answer.strip(),
        "created_at": datetime.datetime.now(datetime.timezone.utc)
    }
    result = flashcards_collection.insert_one(flashcard_document)
    return str(result.inserted_id)

def get_flashcards_by_topic(topic: str) -> list:
    """
    Retrieves and returns all flashcards matching a specific topic.
    """
    search_topic = topic.strip().title()
    query = {"topic": search_topic}
    cursor = flashcards_collection.find(query)
    return list(cursor)
