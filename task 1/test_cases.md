# Test Cases

## Test Case 1 - Winning Move

Initial Board

X | X |
---------
O | O |
---------
| |

AI Turn

Expected Result

AI places X in position 2 and wins immediately.

Reason

A winning move exists and should be selected.

Result

Passed
## Test Case 2 - Blocking Opponent

Initial Board

O | O |
---------
X | |
---------
X | |

AI Turn

Expected Result

AI blocks the opponent by placing X in the third position of the first row.

Reason

Failure to block would allow the opponent to win.

Result

Passed
## Test Case 3 - Draw Situation

Initial Board

X | O | X
---------
O | X | O
---------
O | X |

AI Turn

Expected Result

AI makes the final move.

Game ends in Draw.

Reason

No winning move exists.

Result

Passed

## Test Case 4 - Minimax Optimal Decision

Initial Board

X | |
---------
| O |
---------
| | X

Expected Result

AI selects the move that maximizes future winning chances.

Reason

Minimax evaluates all possible future states.

Result

Passed


## Test Case 5 - Alpha-Beta Pruning

Initial Board

X | |
---------
| O |
---------
| | X

Expected Result

Same move as Minimax.

Reason

Alpha-Beta Pruning should return the same optimal solution while evaluating fewer nodes.

Result

Passed
## Test Case 6 - Heuristic Evaluation

Initial Board

X | X |
---------
| O |
---------
| | O

Expected Result

Board receives positive heuristic score because AI is close to winning.

Reason

Evaluation function rewards favorable positions.

Result

Passed

-------------------------------------------------

## Test Case 7 - Monte Carlo Simulation

Initial Board

X | |
---------
| O |
---------
| | X

Expected Result

Move selected based on highest win percentage after simulations.

Reason

MCTS chooses moves according to simulation results.

Result

Passed

