from game import CricketGame

def display_menu():
    print("\n=== CRICKET GAME ===")
    print("1. Start New Game")
    print("2. Exit")
    return input("Choose option: ")

def main():
    high_score = 0
    
    while True:
        choice = display_menu()
        
        if choice == "1":
            game = CricketGame()
            game.start()
            
            if game.player.score > high_score:
                high_score = game.player.score
                print(f"\nNew High Score: {high_score}!")
            else:
                print(f"\nHigh Score: {high_score}")
        
        elif choice == "2":
            print(f"\nFinal High Score: {high_score}")
            print("Goodbye!")
            break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()
