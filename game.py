import random

RED = "\033[91m"
GREEN = "\033[92m"
RESET = "\033[0m"

class Player:
    def __init__(self):
        self.score = 0
        self.is_out = False

    def add_runs(self, runs):
        self.score += runs

    def get_out(self):
        self.is_out = True

class Bowler:
    def deliver(self):
        return random.randint(1, 6)

class CricketGame:
    def __init__(self):
        self.player = Player()
        self.bowler = Bowler()

    def play_ball(self):
        user_shot = int(input("Enter your shot (1-6): "))
        ball = self.bowler.deliver()
        
        print(f"bowler delivered: {ball}\n")

        if user_shot == ball:
            print(f"{RED}OUT! bowled.....{RESET}")
            self.player.get_out()
        else:
            self.player.add_runs(user_shot)
            print(f"{GREEN}Nice shot! Total score: {self.player.score}\n{RESET}")

    def start(self):
        print("Are you ready batsman\n"
              "Hit between (1-6).\n"
              "if bowler matches the shot >> you are out!\n")
        
        while not self.player.is_out:
            try:
                self.play_ball()
            except:
                print("Bro enter a valid number")

        print(f"Your final score: {self.player.score}\n"
              "Thanks for playing")

if __name__ == "__main__":
    game = CricketGame()
    game.start()
