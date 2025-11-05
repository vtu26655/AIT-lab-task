# Simple Facts System in Python

def facts_system():
    # Knowledge base (fact storage)
    facts = {
        "sky": "blue",
        "grass": "green",
        "sun": "hot",
        "water": "wet",
        "dog": "mammal",
        "cat": "mammal"
    }

    print("Welcome to the Simple Facts System!")
    print("You can ask questions like 'what is the color of sky?' or type 'exit' to quit.\n")

    while True:
        question = input("You: ").lower()

        if question == "exit":
            print("System: Goodbye!")
            break

        elif "color of" in question:
            # Extract object name
            item = question.replace("what is the color of", "").replace("?", "").strip()
            if item in facts:
                print(f"System: The color of {item} is {facts[item]}.")
            else:
                print(f"System: I don't know the color of {item}.")

        elif "what is" in question:
            # Extract fact subject
            item = question.replace("what is", "").replace("?", "").strip()
            if item in facts:
                print(f"System: {item.capitalize()} is {facts[item]}.")
            else:
                print(f"System: I have no information about {item}.")

        elif "add" in question:
            # Allow user to add new facts
            print("System: Let's add a new fact!")
            subject = input("Enter the subject: ").lower()
            predicate = input(f"What is {subject}? ").lower()
            facts[subject] = predicate
            print(f"System: Added — {subject} is {predicate}.")

        else:
            print("System: Sorry, I can't understand that question.")

# Run the system
facts_system()
