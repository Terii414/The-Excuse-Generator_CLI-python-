import random

def generate_excuse():
    who = ['the dog', 'my grandma', 'his turtle', 'my bird']
    what = ['eat', 'pissed', 'crushed', 'broked']
    when = ['before the class', 'right in time', 'when I finished', 'during my lunch', 'while I was praying']
    
    random_who = random.choice(who)
    random_what = random.choice(what)
    random_when = random.choice(when)
    
    excuse = f"The {random_who} {random_what} my homework {random_when}"
    return excuse

if __name__ == "__main__":
    print("🎭 Welcome to the Excuse Generator! 🎭")
    print("-" * 40)
    
    while True:
        print("\nWhat would you like to do?")
        print("1. Generate a random excuse")
        print("2. Exit")
        
        choice = input("Enter your choice (1 or 2): ")
        
        if choice == "1":
            excuse = generate_excuse()
            print(f"\n🎪 Your excuse: {excuse}")
        elif choice == "2":
            print("\n👋 Thanks for using the Excuse Generator!")
            break
        else:
            print("\n❌ Invalid choice. Please enter 1 or 2.")