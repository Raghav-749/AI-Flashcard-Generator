import os
import json
from typing import List
from dotenv import load_dotenv
from pydantic import BaseModel, Field
from google import genai
from google.genai import types

# Load environment variables from the .env file
load_dotenv()

# Verify the API key is set
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
if not GEMINI_API_KEY:
    raise ValueError(
        "GEMINI_API_KEY environment variable not found. "
        "Please check that you have created a .env file containing GEMINI_API_KEY."
    )

# Initialize the modern Gemini Client
# It automatically uses GEMINI_API_KEY from the environment, but we can pass it explicitly
client = genai.Client(api_key=GEMINI_API_KEY)

# 1. Define the Pydantic schemas for Structured Output.
# This forces the Gemini API to return data matching this exact schema.
class Flashcard(BaseModel):
    question: str = Field(
        description="A clear, concise question about a key concept in the text."
    )
    answer: str = Field(
        description="A direct and informative answer to the question based on the text."
    )

class FlashcardGenerationResult(BaseModel):
    topic: str = Field(
        description="The main subject or topic area of the study notes."
    )
    flashcards: List[Flashcard] = Field(
        description="A list of generated flashcards containing question and answer pairs."
    )


def generate_flashcards(topic: str, raw_text: str) -> dict:
    """
    Generates structured flashcards from raw study notes using Gemini.
    
    Parameters:
        topic (str): The general topic specified by the user.
        raw_text (str): The raw study notes to extract flashcards from.
        
    Returns:
        dict: A dictionary containing the topic and the list of flashcard objects.
    """
    prompt = (
        f"You are an expert study assistant. Your task is to read the raw study notes below "
        f"and generate a set of high-quality flashcards for the topic '{topic}'. "
        f"Make sure to extract key definitions, concepts, and relationships.\n\n"
        f"Raw Study Notes:\n{raw_text}"
    )
    
    try:
        # Use gemini-2.5-flash as the fast and capable model for general text tasks
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt,
            config=types.GenerateContentConfig(
                # Enforce JSON output format
                response_mime_type="application/json",
                # Pass the Pydantic class to dictate the JSON structure
                response_schema=FlashcardGenerationResult,
                # Optional: configure temperature for creativity vs detail (0.2 is good for facts)
                temperature=0.2,
            )
        )
        
        # Access the parsed Pydantic object directly
        # The new SDK automatically parses the JSON response into our FlashcardGenerationResult model
        parsed_result: FlashcardGenerationResult = response.parsed
        
        # Convert Pydantic object back to a standard Python dictionary to return
        return parsed_result.model_dump()
        
    except Exception as e:
        print(f"❌ Error communicating with Gemini API: {e}")
        raise e


if __name__ == "__main__":
    print("\n--- Running AI Core Layer Verification ---")
    
    # Sample study notes about Object-Oriented Programming (OOP)
    sample_topic = "Object-Oriented Programming"
    sample_notes = """
    Object-oriented programming (OOP) is a programming paradigm based on the concept of "objects", 
    which can contain data and code: data in the form of fields (often known as attributes or properties), 
    and code, in the form of procedures (often known as methods).
    
    There are four main pillars of OOP:
    1. Encapsulation: This wraps the data (variables) and code (methods) together as a single unit. 
       It restricts direct access to some of an object's components, which is useful for security 
       and preventing accidental modification.
    2. Inheritance: This is the mechanism of basing an object or class upon another object or class, 
       retaining similar implementation. It allows a child class to inherit fields and methods of a parent class.
    3. Polymorphism: This allows objects of different classes to be treated as objects of a common superclass. 
       The most common use is when a parent class reference is used to refer to a child class object.
    4. Abstraction: This is the concept of hiding the internal implementation details and showing only the essential 
       features of the object. For example, a user interacts only with a clean interface while complex logic is hidden.
    """
    
    print(f"\nSending study notes on '{sample_topic}' to Gemini...")
    try:
        result_dict = generate_flashcards(sample_topic, sample_notes)
        
        # Pretty print the final dictionary response
        print("\n🎉 Received Valid Structured JSON Output from Gemini:")
        print(json.dumps(result_dict, indent=2))
        
    except Exception as e:
        print(f"\n❌ Test failed: {e}")
        print("Please check your GEMINI_API_KEY in the .env file.")
        
    print("\n--- Verification Finished ---")
