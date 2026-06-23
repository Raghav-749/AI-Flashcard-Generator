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
    # 1. Establish connection to MongoDB Atlas
    # The client handles connection pooling automatically
    client = MongoClient(MONGO_URI)
    
    # Send a ping to confirm a successful connection
    # This helps catch credential or network issues immediately
    client.admin.command('ping')
    print("✅ Successfully connected to MongoDB Atlas!")
    
    # 2. Access the database and collection
    # If the database and collection don't exist yet, MongoDB creates them
    # automatically when we first insert a document.
    db = client["study_assistant"]
    flashcards_collection = db["flashcards"]

except (ConnectionFailure, ConfigurationError) as e:
    print(f"❌ Connection to MongoDB Atlas failed: {e}")
    raise e

def save_flashcard(topic: str, question: str, answer: str) -> str:
    """
    Inserts a single flashcard document into the collection.
    
    Parameters:
        topic (str): The subject area of the flashcard (e.g., 'Python', 'History').
        question (str): The flashcard question.
        answer (str): The flashcard answer.
        
    Returns:
        str: The string representation of the inserted document's unique ID (_id).
    """
    # Create the document dictionary
    # It's best practice to normalize topics (e.g. strip whitespace and convert to lowercase/titlecase)
    # and include a creation timestamp.
    flashcard_document = {
        "topic": topic.strip().title(),
        "question": question.strip(),
        "answer": answer.strip(),
        "created_at": datetime.datetime.now(datetime.timezone.utc)
    }
    
    # Insert the document into the collection
    result = flashcards_collection.insert_one(flashcard_document)
    
    print(f"💾 Flashcard saved! Inserted ID: {result.inserted_id}")
    return str(result.inserted_id)

def get_flashcards_by_topic(topic: str) -> list:
    """
    Retrieves and returns all flashcards matching a specific topic.
    
    Parameters:
        topic (str): The topic to filter by.
        
    Returns:
        list: A list of flashcard documents matching the query.
    """
    # Query with a case-insensitive match or match the standardized titlecase topic
    search_topic = topic.strip().title()
    query = {"topic": search_topic}
    
    # Find all documents matching the query
    cursor = flashcards_collection.find(query)
    
    # Convert the cursor to a standard Python list
    flashcards = list(cursor)
    return flashcards

if __name__ == "__main__":
    print("\n--- Running Database Layer Verification ---")
    
    # Test inserting a dummy flashcard
    test_topic = "Python Basics"
    test_question = "What is a list comprehension in Python?"
    test_answer = "A concise way to create lists using a single line of code, like [x for x in range(10)]."
    
    print(f"\n1. Attempting to save a test flashcard for topic '{test_topic}'...")
    inserted_id = save_flashcard(test_topic, test_question, test_answer)
    
    print(f"\n2. Retrieving flashcards for topic '{test_topic}'...")
    retrieved_cards = get_flashcards_by_topic(test_topic)
    
    print(f"   Found {len(retrieved_cards)} flashcard(s) for '{test_topic}':")
    for index, card in enumerate(retrieved_cards, 1):
        print(f"\n   Flashcard #{index}:")
        print(f"   ID:       {card.get('_id')}")
        print(f"   Topic:    {card.get('topic')}")
        print(f"   Question: {card.get('question')}")
        print(f"   Answer:   {card.get('answer')}")
        print(f"   Created:  {card.get('created_at')}")
    
    print("\n--- Verification Finished ---")
