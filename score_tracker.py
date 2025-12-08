BLUE = "\033[94m"
RED = "\033[91m"
GREEN = "\033[92m"
YELLOW="\033[93m"
WHITE="\033[0m"


class ScoreTracker:
    def __init__(self):
        self.total =0
        self.out = False

    def update_score(self,batsman_run,bowlers_ball):
        while True:
            if batsman_run == bowlers_ball:
                self.out = True
                break
            
            else :
                self.total +=batsman_run
                print(f"{GREEN}\ntotal score : {self.total}{WHITE}")
            return self.out
