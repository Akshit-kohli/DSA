# Sudoku Solver

## Definition
**What it does:** Fills a 9x9 grid with digits so each column, row, and 3x3 subgrid contain all digits 1-9.

## Identification (Pehchan)
**When to use it / Signature Trait:** Constraint satisfaction; backtracking.

---

## Information
`Sudoku Solver` is a classic algorithm in computer science.
- It is commonly used to demonstrate recursion and backtracking on a 2D matrix.

## C Implementation

### Standard Implementation (Array/Grid)
```c
#include <stdio.h>
#include <stdbool.h>

#define N 9

void printGrid(int grid[N][N]) {
    for (int row = 0; row < N; row++) {
        for (int col = 0; col < N; col++) {
            printf("%2d", grid[row][col]);
        }
        printf("\n");
    }
}

bool isSafe(int grid[N][N], int row, int col, int num) {
    for (int x = 0; x <= 8; x++)
        if (grid[row][x] == num)
            return false;
            
    for (int x = 0; x <= 8; x++)
        if (grid[x][col] == num)
            return false;
            
    int startRow = row - row % 3, startCol = col - col % 3;
    for (int i = 0; i < 3; i++)
        for (int j = 0; j < 3; j++)
            if (grid[i + startRow][j + startCol] == num)
                return false;
                
    return true;
}

bool solveSudoku(int grid[N][N], int row, int col) {
    if (row == N - 1 && col == N)
        return true;
        
    if (col == N) {
        row++;
        col = 0;
    }
    
    if (grid[row][col] > 0)
        return solveSudoku(grid, row, col + 1);
        
    for (int num = 1; num <= N; num++) {
        if (isSafe(grid, row, col, num)) {
            grid[row][col] = num;
            if (solveSudoku(grid, row, col + 1))
                return true;
        }
        grid[row][col] = 0;
    }
    return false;
}

int main() {
    int grid[N][N] = {
        { 3, 0, 6, 5, 0, 8, 4, 0, 0 },
        { 5, 2, 0, 0, 0, 0, 0, 0, 0 },
        { 0, 8, 7, 0, 0, 0, 0, 3, 1 },
        { 0, 0, 3, 0, 1, 0, 0, 8, 0 },
        { 9, 0, 0, 8, 6, 3, 0, 0, 5 },
        { 0, 5, 0, 0, 9, 0, 6, 0, 0 },
        { 1, 3, 0, 0, 0, 0, 2, 5, 0 },
        { 0, 0, 0, 0, 0, 0, 0, 7, 4 },
        { 0, 0, 5, 2, 0, 6, 3, 0, 0 }
    };
    
    if (solveSudoku(grid, 0, 0))
        printGrid(grid);
    else
        printf("No solution exists");
        
    return 0;
}
```

*Note: Linked List and Tree implementations are omitted as they are not suitable data structures for this problem.*

## Complexity
- **Time Complexity:** O(9^(N*N)). For every unassigned index, there are 9 possible options.
- **Space Complexity:** O(N*N) for the 2D array matrix and recursion stack space.

## Positives and Negatives
### Positives:
- Provides a structured approach to solving specific computational problems.
- Efficient enough for typical 9x9 puzzles.

### Negatives:
- The time complexity can grow large if the search space isn't constrained effectively.
