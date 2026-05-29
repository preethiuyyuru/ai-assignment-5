# Task 1
# Search Algorithms in Tic-Tac-Toe

## Intro
 I selectd the Tic-Tac-Toe game as the test environment because it is simple, has a finite number of states, and its easy to understand in terms of the working of search algorithms.

The following algorithms were implemented:

1. Minimax
2. Alpha-Beta Pruning
3. Heuristic Alpha-Beta Search
4. Monte Carlo Tree Search (MCTS)


## Problem Statement

In Tic-Tac-Toe, two players take turns placing marks on a 3×3 board.

- AI Player = X
- Human Player = O

The objective of the AI is to choose the best possible move at every turn.


# 1. Minimax Algorithm

## Theory

Minimax is a game-tree search algorithm used in two-player games.

The algorithm assumes:

- The AI always tries to maximize its score.
- The opponent always tries to minimize the AI's score.

The algorithm explores every possible future game state and chooses the move that gives the best outcome.

### Evaluation Values

| State | Score |
|---------|---------|
| AI Wins | +1 |
| Human Wins | -1 |
| Draw | 0 |

### Working

1. Generate all possible moves.
2. Simulate future game states.
3. Continue until a terminal state is reached.
4. Assign scores.
5. Propagate scores upward.
6. Select the move with the highest score.

### Advantages

- Always finds the optimal move.
- Guarantees best decision.

### Disadvantages

- Slow for large game trees.
- Evaluates many unnecessary states.


# 2. Alpha-Beta Pruning

## Theory

Alpha-Beta Pruning is an optimization of the Minimax algorithm.

It produces the same result as Minimax but evaluates fewer nodes.

### Important Terms

Alpha (α)
= Best value found so far for the maximizing player.

Beta (β)
= Best value found so far for the minimizing player.

### Pruning Condition

If:

β ≤ α

then the remaining branch is ignored because it cannot improve the result.

### Working

1. Start Minimax search.
2. Maintain alpha and beta values.
3. Skip branches that cannot affect the final decision.
4. Return the same optimal move as Minimax.

### Advantages

- Faster than Minimax.
- Reduces computation.
- Produces the same answer.


# 3. Heuristic Alpha-Beta Search

## Theory

In large search spaces, exploring the complete tree is expensive.

Heuristic Alpha-Beta introduces:

- Depth limit
- Evaluation function

Instead of searching until the end of the game, the algorithm stops at a certain depth and estimates the quality of the board.

### Heuristic Used

+10 points

If AI has:

X X _

in a row.

-10 points

If Human has:

O O _

in a row.

### Working

1. Search only up to depth = 3.
2. Apply heuristic evaluation.
3. Estimate board strength.
4. Select move with highest score.

### Advantages

- Faster search.
- Useful for large games.
- Reduces memory usage.

### Disadvantages

- May not always find the perfect move.
- Depends on heuristic quality.


# 4. Monte Carlo Tree Search (MCTS)

## Theory

Monte Carlo Tree Search uses random simulations to estimate the best move.

Instead of evaluating every possibility, it performs many random game simulations.

The move with the highest success rate is selected.

### Phases of MCTS

1. Selection
2. Expansion
3. Simulation
4. Backpropagation

### Simplified Implementation

For every legal move:

1. Make the move.
2. Play 100 random games.
3. Count wins.
4. Select the move with the highest number of wins.

### Advantages

- Works well in large search spaces.
- Does not require full tree exploration.

### Disadvantages

- Results depend on number of simulations.
- Not always optimal.


# Conclusion

The four search algorithms were successfully implemented and tested using Tic-Tac-Toe.

Observations:

- Minimax guarantees optimal moves.
- Alpha-Beta Pruning improves efficiency while maintaining optimality.
- Heuristic Alpha-Beta reduces computation using evaluation functions.
- Monte Carlo Tree Search uses random simulations to estimate the best move.

