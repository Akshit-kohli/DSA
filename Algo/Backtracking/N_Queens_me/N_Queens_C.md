# N Queens

## Definition
**What it does:** Places N queens on an NxN chessboard so none attack each other.

## Identification (Pehchan)
**When to use it / Signature Trait:** Classic backtracking; state-space search constraints.

---

## Information
`N Queens` is a classic algorithm in computer science.
- It operates on a grid/matrix to yield a specific output depending on the problem constraints.

## C Implementation

### Standard Implementation (Array/Grid)
```c
#include <stdio.h>
#include <stdlib.h>
#include <stdbool.h>

void printSolution(int** board, int n) {
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < n; j++) {
            printf("%s ", board[i][j] ? "Q" : ".");
        }
        printf("\n");
    }
    printf("\n");
}

bool isSafe(int** board, int row, int col, int n) {
    int i, j;

    for (i = 0; i < col; i++)
        if (board[row][i])
            return false;

    for (i = row, j = col; i >= 0 && j >= 0; i--, j--)
        if (board[i][j])
            return false;

    for (i = row, j = col; j >= 0 && i < n; i++, j--)
        if (board[i][j])
            return false;

    return true;
}

bool solveNQUtil(int** board, int col, int n) {
    if (col >= n) {
        printSolution(board, n);
        return true;
    }

    bool res = false;
    for (int i = 0; i < n; i++) {
        if (isSafe(board, i, col, n)) {
            board[i][col] = 1;
            res = solveNQUtil(board, col + 1, n) || res;
            board[i][col] = 0;
        }
    }
    return res;
}

void solveNQ(int n) {
    int** board = (int**)malloc(n * sizeof(int*));
    for (int i = 0; i < n; i++) {
        board[i] = (int*)calloc(n, sizeof(int));
    }

    if (!solveNQUtil(board, 0, n)) {
        printf("Solution does not exist\n");
    }

    for (int i = 0; i < n; i++) {
        free(board[i]);
    }
    free(board);
}

int main() {
    int n = 4;
    printf("N Queens solutions for N = %d:\n\n", n);
    solveNQ(n);
    return 0;
}
```

*Note: Linked List and Tree implementations are omitted as they are not suitable data structures for this algorithm.*

## Complexity
- **Time Complexity:** O(N!) in the worst case as it explores all possible configurations.
- **Space Complexity:** O(N^2) for the board matrix, or O(N) if optimized using 1D arrays for column/diagonal tracking.

## Positives and Negatives
### Positives:
- Provides a structured approach to solving specific computational problems.
- Great for demonstrating constraint satisfaction and backtracking concepts.

### Negatives:
- Exponential time complexity makes it very slow for large N.
