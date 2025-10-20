import random

moves = ['rock', 'paper', 'scissors']


class Player:
    def move(self):
        return 'rock'

    def learn(self, my_move, their_move):
        pass


class AllRockPlayer(Player):
    """A player that always plays rock."""
    def move(self):
        return 'rock'

    def learn(self, my_move, their_move):
        pass


class RandomPlayer(Player):
    """A player that chooses its move randomly."""
    def move(self):
        return random.choice(moves)


class HumanPlayer(Player):
    """A player that gets moves from user input."""
    def move(self):
        while True:
            choice = input("Enter your move (rock, paper, scissors): ").lower()
            if choice in moves:
                return choice
            print("Invalid move. Please try again.")


class ReflectPlayer(Player):
    """A player that copies the opponent's last move."""
    def __init__(self):
        self.last_opponent_move = random.choice(moves)

    def move(self):
        return self.last_opponent_move

    def learn(self, my_move, their_move):
        self.last_opponent_move = their_move


class CyclePlayer(Player):
    """A player that cycles through the moves in sequence."""
    def __init__(self):
        self.last_move = random.choice(moves)

    def move(self):
        current_index = moves.index(self.last_move)
        next_index = (current_index + 1) % len(moves)
        self.last_move = moves[next_index]
        return self.last_move

    def learn(self, my_move, their_move):
        self.last_move = my_move


def beats(one, two):
    return ((one == 'rock' and two == 'scissors') or
            (one == 'scissors' and two == 'paper') or
            (one == 'paper' and two == 'rock'))


class Game:
    def __init__(self, p1, p2):
        self.p1 = p1
        self.p2 = p2
        self.p1_score = 0
        self.p2_score = 0

    def play_round(self):
        move1 = self.p1.move()
        move2 = self.p2.move()
        print(f"Player 1: {move1}  Player 2: {move2}")
        if beats(move1, move2):
            self.p1_score += 1
            print("Player 1 wins this round!")
        elif beats(move2, move1):
            self.p2_score += 1
            print("Player 2 wins this round!")
        else:
            print("It's a tie!\n"
                  "Nobody wins this round")
        print(f"Score: Player 1 = {self.p1_score}, "
              f"Player 2 = {self.p2_score}\n")
        self.p1.learn(move1, move2)
        self.p2.learn(move2, move1)

    def play_game(self):
        print("Game start!")
        for round in range(3):
            print(f"Round  {round + 1}:")
            self.play_round()
        print("Game over!")
        print(f"Final Score: Player 1 = {self.p1_score}, "
              f"Player 2 = {self.p2_score}")
        if self.p1_score > self.p2_score:
            print("Player 1 wins the game!")
        elif self.p2_score > self.p1_score:
            print("Player 2 wins the game!")
        else:
            print("The game ends in a tie!")


def get_opponent():
    """gets the opponent based on selected difficulty"""
    while True:
        print("\nSelect game level:\n")
        print("1 - Beginner.")
        print("2 - Easy.")
        print("3 - Medium.")
        print("4 - Hard.")

        choice = input("\nEnter your choice(1-4): ")

        if choice == "1":
            return AllRockPlayer()
        elif choice == "2":
            return ReflectPlayer()
        elif choice == "3":
            return CyclePlayer()
        elif choice == "4":
            return RandomPlayer()
        else:
            print("Invalid choice. Please select 1-4.")


if __name__ == '__main__':
    print("Welcome to Rock, Paper, Scissors!")
    opponent = get_opponent()
    game = Game(HumanPlayer(), opponent)
    game.play_game()
