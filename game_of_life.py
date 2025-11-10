from typing import List, Callable
import random

N = 5
ROUNDS = 50

REPROD_NUM = 3
LONELY_NUM = 2
DENSE_NUM = 3


class Coords:
    def __init__(self, row: int, col: int) -> None:
        self.row = row
        self.col = col

    def neighbors(self, lim: int) -> List["Coords"]:
        """Returns list of neighbors within limXlim board"""
        neighbors = (
            Coords(self.row - 1, self.col - 1), Coords(self.row, self.col - 1), Coords(self.row - 1, self.col),
            Coords(self.row - 1, self.col + 1), Coords(self.row + 1, self.col - 1), Coords(self.row, self.col + 1),
            Coords(self.row + 1, self.col + 1), Coords(self.row + 1, self.col))
        return [c for c in neighbors if 0 <= c.row < lim and 0 <= c.col < lim]


class Board:
    def __init__(self, size: int) -> None:
        self.creature_board: List[List[bool]] = []
        self.init_board(size)
        self.size = size

    def update_board(self) -> None:
        """take 1 turn and update creature_board according to the game rules"""
        score_board = self.calc_neighbor_scores()
        for i in range(self.size):
            for j in range(self.size):
                self.creature_board[i][j] = will_alive(score_board[i][j], self.creature_board[i][j])

    def calc_neighbor_scores(self) -> List[List[int]]:
        """returns list with the dimensions of the board,
            each item represents the number of alive neighbors of said corresponding in creature_board"""
        score_board: List[List[int]] = []
        for i in range(self.size):
            row: List[int] = []
            for j in range(self.size):
                coords = Coords(i, j)
                alive_neighbors = [c for c in coords.neighbors(self.size) if self.has_creature(c)]
                row.append(len(alive_neighbors))
            score_board.append(row)
        return score_board

    def has_creature(self, coords: Coords) -> bool:
        return self.creature_board[coords.row][coords.col]

    def init_board(self, size: int) -> None:
        for _ in range(size):
            self.creature_board.append([])
        for row in self.creature_board:
            for _ in range(size):
                row.append(random.choice((True, False)))

    def print_board(self) -> None:
        for row in self.creature_board:
            for cell in row:
                print('X' if cell else '-', end=' ')
            print()
        print()


def will_alive(score: int, is_alive: bool) -> bool:
    """Returns if cell will survive this turn according to the rules
    :param score: number of alive neighbors of said cell
    :param is_alive: was the cell alive in the current turn"""
    return (is_alive and LONELY_NUM <= score <= DENSE_NUM) or ((not is_alive) and score == REPROD_NUM)


def main() -> None:
    board = Board(N)
    for i in range(ROUNDS):
        board.print_board()
        board.update_board()


if __name__ == "__main__":
    main()
