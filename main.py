from rapidfuzz import fuzz

def normalize(text):
    """Normalize text by converting to lowercase and removing extra spaces."""
    return text.lower().strip()

def is_variant(a, b, threshold=85):
    return fuzz.ratio(normalize(a), normalize(b)) >= threshold

def main():
    """Main function to take two input strings and check if they are the same."""
    print("String Comparison Tool")
    print("Type 'exit' at any time to quit\n")
    
    while True:
        print("Enter two strings to compare:")
        string1 = input("First string: ")
        
        # Check if user wants to exit
        if string1.lower() == "exit":
            print("\nGoodbye!")
            break
        
        string2 = input("Second string: ")
        
        # Check if user wants to exit
        if string2.lower() == "exit":
            print("\nGoodbye!")
            break
        
        # Check for exact match
        if string1 == string2:
            print("\n✓ The strings are exactly the same!")
        elif normalize(string1) == normalize(string2):
            print("\n✓ The strings are the same (ignoring case and spaces)!")
        elif is_variant(string1, string2):
            print(f"\n✓ The strings are similar (fuzzy match with 85% similarity)")
            similarity = fuzz.ratio(normalize(string1), normalize(string2))
            print(f"Similarity score: {similarity}%")
        else:
            print("\n✗ The strings are different!")
            similarity = fuzz.ratio(normalize(string1), normalize(string2))
            print(f"Similarity score: {similarity}%")
        
        print()  # Empty line for readability

if __name__ == "__main__":
    main()
