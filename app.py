class Game:
    def __init__(self):
        self.turn = 'X'
        self.tie = False
        self.winner = None
        self.board = {
            'a1': None, 'b1': None, 'c1': None,
            'a2': None, 'b2': None, 'c2': None,
            'a3': None, 'b3': None, 'c3': None,
        }
    def play_game(self):
        print('Shall we play a game?')

game_instance = Game()
game_instance.play_game()

# Debug check: inspect raw board state on the instance
# print(game_instance.board)