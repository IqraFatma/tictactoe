# Tic-Tac-Toe using Minimax

## Name
Iqra Fatma

## Student ID
S23208812

## Project Description
In this assignment, I implemented an unbeatable Tic-Tac-Toe AI using the Minimax algorithm. 
The AI evaluates all possible game states recursively and always chooses the optimal move. 
Because of this, the player can never win — only tie or lose.

## Implementation Approach
I implemented the following functions:

- player(): Determines whose turn it is
- actions(): Returns all valid empty cells
- result(): Creates a new board after a move using deep copy
- winner(): Checks rows, columns, and diagonals
- terminal(): Detects when the game ends
- utility(): Returns scores (1, -1, 0)
- minimax(): Uses recursive Minimax with max_value() and min_value()

Minimax treats:
- X as maximizing player
- O as minimizing player

It explores every possible move and selects the best outcome.

## Challenges Faced
- Understanding recursion in Minimax
- Avoiding modifying the original board
- Handling all win conditions correctly

I solved these by using deepcopy and helper functions.

## How to Run
Install dependencies:

pip install -r requirements.txt

Run the game:

python runner.py

## Bonus
YES

