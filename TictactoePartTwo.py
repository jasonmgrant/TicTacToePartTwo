# import random library
import random
import time

class TictactoePartTwo:
    # initialize a constructor 
    def __init__(self):
        # initialize fields
        self.AI = 'X'
        self.Player = 'O'
        self.size = 25
        self.needed = 5
        self.board = [["" for _ in range(self.size)] for _ in range(self.size)]
        self.positionX = []  # will store full 5-in-a-row lines for AI: [ [(r,c),...], ... ]
        self.positionO = []  # will store full 5-in-a-row lines for Player

    # make function to display board
    def displayboard(self):
        for row in self.board:
            print(" ".join(cell if cell != "" else "." for cell in row))

    # reusable: check for empty space within bounds
    def isValidMove(self, r, c):
        return 0 <= r < self.size and 0 <= c < self.size and self.board[r][c] == ""

    # place a piece if valid; also record single move positions
    def makeMove(self, r, c, player):
        if self.isValidMove(r, c):
            self.board[r][c] = player
            if player == self.AI:
                self.positionX.append((r, c))  # store single move (separate from winning lines)
            else:
                self.positionO.append((r, c))
            return True
        return False

    # count X marks on board (not 5-in-a-rows)
    def countCrosses(self):
        return sum(cell == self.AI for row in self.board for cell in row)

    # CORE: find and store ALL 5-in-a-rows; return count ----
    def winCondition(self, player):
        size = self.size
        needed = self.needed
        opponent = self.AI if player == self.Player else self.Player
        count = 0

        # We'll store full 5-cells lines into positionX / positionO
        store = self.positionX if player == self.AI else self.positionO

        # Horizontal
        for r in range(size):
            for c in range(size - needed + 1):
                cells = [(r, c + i) for i in range(needed)]
                if all(self.board[x][y] == player for x, y in cells):
                    # (Optional) ignore if blocked by opponent — not needed if you just want pure lines
                    store.append(cells)
                    count += 1

        # Vertical
        for r in range(size - needed + 1):
            for c in range(size):
                cells = [(r + i, c) for i in range(needed)]
                if all(self.board[x][y] == player for x, y in cells):
                    store.append(cells)
                    count += 1

        # Diagonal (down-right)
        for r in range(size - needed + 1):
            for c in range(size - needed + 1):
                cells = [(r + i, c + i) for i in range(needed)]
                if all(self.board[x][y] == player for x, y in cells):
                    store.append(cells)
                    count += 1

        # Diagonal (up-right)
        for r in range(needed - 1, size):
            for c in range(size - needed + 1):
                cells = [(r - i, c + i) for i in range(needed)]
                if all(self.board[x][y] == player for x, y in cells):
                    store.append(cells)
                    count += 1

        return count
    

    # a function that checks if the board is full
    def isDraw(self):
        return all(self.board[r][c] != "" for r in range(self.size) for c in range(self.size))

    def AIMove(self):
        size = self.size

        # 1. Try to win now
        for r in range(size):
            for c in range(size):
                if self.isValidMove(r, c):
                    self.board[r][c] = self.AI
                    if self.winCondition(self.AI) > 0:
                        return
                    self.board[r][c] = ""

        # 2. Block opponent's immediate win
        for r in range(size):
            for c in range(size):
                if self.isValidMove(r, c):
                    self.board[r][c] = self.Player
                    if self.winCondition(self.Player) > 0:
                        self.board[r][c] = self.AI
                        return
                    self.board[r][c] = ""

        # 3. Else random move
        empties = [(r, c) for r in range(size) for c in range(size) if self.isValidMove(r, c)]
        if empties:
            r, c = random.choice(empties)
            self.makeMove(r, c, self.AI)

    # function for player movement
    def playerMove(self):
        while True:
            try:
                row = int(input("Enter row (0-24): ").strip())
                col = int(input("Enter col (0-24): ").strip())
            except ValueError:
                print("Please enter integers.")
                continue

            if not (0 <= row < self.size and 0 <= col < self.size):
                print("Out of bounds. Try again.")
                continue
            if not self.makeMove(row, col, self.Player):
                print("Invalid move (occupied). Try again.")
                continue
            return row, col

    # Function that runs the game
    def playGame(self, duration=100):
        print("Starting TicTacToe")
        first = random.randint(1, 2)

        if first == 1:
            print("Player goes first")
        else:
            print("AI goes first!")
            self.AIMove()

        start_time = time.time()

        while True:
            elapsed = time.time() - start_time
            remaining = max(0, duration - int(elapsed))

            # Evaluate scores (number of 5-in-a-rows) each loop
            # Clear previous winning-line storage so it reflects current board only
            # (optional: comment these two lines if you want cumulative storage)
            self.positionX = []
            self.positionO = []
            self.scoreX = self.winCondition(self.AI)
            self.scoreO = self.winCondition(self.Player)

            if remaining == 0:
                print("Time up")
                print("Final Board:")
                self.displayboard()
                print("AI 5-in-a-rows: ", self.scoreX)
                print("Player 5-in-a-rows: ", self.scoreO)
                print("AI winning lines:", self.positionX)
                print("Player winning lines:", self.positionO)

                if self.scoreX > self.scoreO:
                    print("AI wins with more 5-in-a-rows!")
                elif self.scoreO > self.scoreX:
                    print("Player wins with more 5-in-a-rows!")
                else:
                    print("It’s a tie!")
                break

            print(f"\nTime left: {remaining} seconds\n")
            self.displayboard()

            # Player move
            self.playerMove()

            # AI move
            self.AIMove()


# main driver
def main():
    game = TictactoePartTwo()
    game.playGame()

if __name__ == "__main__":
    main()
