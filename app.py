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
    
    def print_board(self):
        b = self.board
        print(f"""
            A   B   C
        1)  {b['a1'] or ' '} | {b['b1'] or ' '} | {b['c1'] or ' '}
            ----------
        2)  {b['a2'] or ' '} | {b['b2'] or ' '} | {b['c2'] or ' '}
            ----------
        3)  {b['a3'] or ' '} | {b['b3'] or ' '} | {b['c3'] or ' '}
        """)

    def print_message(self):
        if self.tie:
            print('Tie game!')
        elif self.winner:
            print(f'{self.winner} wins the game!')
        else:
            print(f"It's player {self.turn}'s turn!")

    def render(self):
        self.print_board()
        self.print_message()

    def get_move(self):
        while True:
            move = input(f"Enter a valid move (example: A1): ").lower()
            if move in self.board and self.board[move] is None:
                self.board[move] = self.turn
                break
            else:
                print('Invalid move, try again.')

    def check_for_winner(self):
        b = self.board
        winning_combos = [
            ['a1', 'b1', 'c1'],
            ['a2', 'b2', 'c2'],
            ['a3', 'b3', 'c3'],
            ['a1', 'a2', 'a3'],
            ['b1', 'b2', 'b3'],
            ['c1', 'c2', 'c3'],
            ['a1', 'b2', 'c3'],
            ['c1', 'b2', 'a3'],
        ]
        for combo in winning_combos:
            if b[combo[0]] and b[combo[0]] == b[combo[1]] == b[combo[2]]:
                self.winner = self.turn
                break
    
    def check_for_tie(self):
        if all(self.board.values()) and self.winner is None:
            self.tie = True
    
    def switch_turn(self):
        self.turn = {'X': 'O', 'O': 'X'}[self.turn]
    
    def play_game(self):
        print('Shall we play a game?')
        while self.winner is None and self.tie is False:
            self.render()
            self.get_move()
            # self.board['a1'] = 'X'
            # self.board['b1'] = 'X'
            # self.board['c1'] = 'X'
            # self.board = {
            #     'a1': 'X', 'b1': 'O', 'c1': 'X',
            #     'a2': 'X', 'b2': 'O', 'c2': 'O',
            #     'a3': 'O', 'b3': 'X', 'c3': 'X',
            # }
            self.check_for_winner()
            self.check_for_tie()
            if self.winner is None and self.tie is False:
                self.switch_turn()
        self.render()


game_instance = Game()
game_instance.play_game()

# Debug check: inspect raw board state on the instance
print(game_instance.board)

print('winner:', game_instance.winner, 'tie:', game_instance.tie, 'turn:', game_instance.turn)
