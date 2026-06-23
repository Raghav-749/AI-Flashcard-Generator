import os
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

# Initialize the Gemini Client
client = genai.Client(api_key=GEMINI_API_KEY)

class Flashcard(BaseModel):
    question: str = Field(description="A clear, concise question about a key concept in the text.")
    answer: str = Field(description="A direct and informative answer to the question based on the text.")

class FlashcardGenerationResult(BaseModel):
    topic: str = Field(description="The main subject or topic area of the study notes.")
    flashcards: List[Flashcard] = Field(description="A list of generated flashcards containing question and answer pairs.")

def generate_flashcards(topic: str, raw_text: str) -> dict:
    """
    Generates structured flashcards from raw study notes using Gemini.
    """
    prompt = (
        f"You are an expert study assistant. Your task is to read the raw study notes below "
        f"and generate a set of high-quality flashcards for the topic '{topic}'. "
        f"Make sure to extract key definitions, concepts, and relationships.\n\n"
        f"Raw Study Notes:\n{raw_text}"
    )
    
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            response_schema=FlashcardGenerationResult,
            temperature=0.2,
        )
    )
    
    parsed_result: FlashcardGenerationResult = response.parsed
    return parsed_result.model_dump()

def generate_revision_guide(raw_notes: str) -> str:
    """
    Transforms raw, complex notes into a simplified, easy-to-read markdown revision guide.
    """
    prompt = (
        "You are an exceptionally skilled teacher and study assistant. Your task is to take the "
        "provided large, complex, and academic study notes and transform them into a 'Simplified Revision Guide'.\n\n"
        "Strictly follow these formatting and stylistic guidelines:\n"
        "1. **Language:** Use extremely simple, clear, and easy-to-understand English.\n"
        "2. **Structure:** Break down long paragraphs into short, skimmable bullet points.\n"
        "3. **Core Concepts:** Do not lose the actual definition or meaning, but explain it using real-world analogies or simple examples.\n"
        "4. **Length:** Reduce the overall size by removing unnecessary filler words, focusing only on high-yield information that is important for exams.\n\n"
        f"Here are the complex notes to simplify:\n{raw_notes}"
    )
    
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
        # Free-text markdown is generated, so no JSON schema or MIME type is specified
    )
    
    return response.text

