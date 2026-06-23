import random
from database import save_flashcard, get_flashcards_by_topic
from ai_core import generate_flashcards, generate_revision_guide

def print_header(title: str):
    """Prints a styled header for the CLI."""
    border = "=" * (len(title) + 6)
    print(f"\n{border}")
    print(f"== {title} ==")
    print(f"{border}")

def handle_generate_flashcards():
    print_header("Generate New Flashcards from Notes")
    
    topic = input("Enter the topic for these notes: ").strip()
    if not topic:
        print("⚠️ Topic cannot be empty. Returning to menu.")
        return

    print("\nPaste or type your raw study notes below.")
    print("👉 Press Enter twice on an empty line when you are finished:")
    
    lines = []
    while True:
        line = input()
        if line == "":
            break
        lines.append(line)
        
    raw_text = "\n".join(lines).strip()
    
    if not raw_text:
        print("⚠️ Study notes cannot be empty. Returning to menu.")
        return

    print(f"\n🧠 Contacting Gemini AI to generate flashcards for '{topic}'...")
    
    try:
        # Call the AI layer to generate flashcards
        result = generate_flashcards(topic, raw_text)
        cards = result.get("flashcards", [])
        
        if not cards:
            print("⚠️ No flashcards were generated. Please try again with more detailed notes.")
            return
            
        print(f"✨ Successfully generated {len(cards)} flashcard(s)!")
        print("💾 Saving flashcards to MongoDB Atlas...")
        
        # Save each card to the database
        saved_count = 0
        for card in cards:
            question = card.get("question")
            answer = card.get("answer")
            if question and answer:
                save_flashcard(topic, question, answer)
                saved_count += 1
                
        print(f"✅ Saved {saved_count} flashcard(s) to the database under topic '{topic.title()}'!")
        
    except Exception as e:
        print(f"❌ Failed to generate or save flashcards: {e}")

def handle_quiz():
    print_header("Take a Quiz on a Topic")
    
    topic = input("Enter the topic you want to quiz yourself on: ").strip()
    if not topic:
        print("⚠️ Topic cannot be empty. Returning to menu.")
        return
        
    print(f"\n🔍 Retrieving flashcards for topic '{topic}'...")
    try:
        # Retrieve cards from the database
        cards = get_flashcards_by_topic(topic)
        
        if not cards:
            print(f"⚠️ No flashcards found for topic '{topic.title()}'.")
            print("💡 Tip: Try generating some flashcards first using Option 1!")
            return
            
        total_questions = len(cards)
        print(f"🎯 Found {total_questions} flashcards! Let's start the quiz.")
        
        # Shuffle cards so the quiz order is randomized
        quiz_cards = list(cards)
        random.shuffle(quiz_cards)
        
        score = 0
        
        for index, card in enumerate(quiz_cards, 1):
            print_header(f"Question {index} of {total_questions}")
            print(f"❓ {card['question']}")
            
            # Wait for user to review and press enter
            input("\n👉 Press Enter to reveal the answer...")
            print(f"💡 Answer: {card['answer']}")
            
            # Simple score tracking
            while True:
                response = input("\nDid you get it right? (y/n): ").strip().lower()
                if response in ['y', 'yes']:
                    score += 1
                    print("🎉 Correct! Good job!")
                    break
                elif response in ['n', 'no']:
                    print("💪 Keep practicing! You'll get it next time.")
                    break
                else:
                    print("⚠️ Invalid input. Please enter 'y' for yes or 'n' for no.")
                    
        # Final Score Report
        percentage = (score / total_questions) * 100
        print_header("Quiz Complete!")
        print(f"📊 Your Score: {score}/{total_questions} ({percentage:.1f}%)")
        if percentage == 100:
            print("🏆 Perfect score! Master class!")
        elif percentage >= 70:
            print("🌟 Great job! You have a solid grasp on this topic.")
        else:
            print("📚 Consider studying these notes a bit more and retaking the quiz.")
            
    except Exception as e:
        print(f"❌ An error occurred during the quiz: {e}")

def handle_simplify_notes():
    print_header("AI Notes Simplifier")
    
    print("\nPaste or type your raw study notes below.")
    print("👉 Press Enter twice on an empty line when you are finished:")
    
    lines = []
    while True:
        line = input()
        if line == "":
            break
        lines.append(line)
        
    raw_text = "\n".join(lines).strip()
    
    if not raw_text:
        print("⚠️ Study notes cannot be empty. Returning to menu.")
        return
        
    print("\n🧠 Contacting Gemini AI to simplify notes...")
    try:
        simplified_guide = generate_revision_guide(raw_text)
        print_header("Simplified Revision Guide")
        print(simplified_guide)
    except Exception as e:
        print(f"❌ Failed to simplify notes: {e}")

def main():
    while True:
        print("\n" + "=" * 40)
        print("     🧠 AI FLASHCARD GENERATOR CLI 🧠     ")
        print("=" * 40)
        print("[1] Generate New Flashcards from Notes")
        print("[2] Take a Quiz on a Topic")
        print("[3] AI Notes Simplifier")
        print("[4] Exit")
        print("=" * 40)
        
        choice = input("Select an option (1-4): ").strip()
        
        if choice == '1':
            handle_generate_flashcards()
        elif choice == '2':
            handle_quiz()
        elif choice == '3':
            handle_simplify_notes()
        elif choice == '4':
            print("\n👋 Thank you for studying! Goodbye.")
            break
        else:
            print("\n⚠️ Invalid selection. Please choose 1, 2, 3, or 4.")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 Program interrupted. Goodbye.")
