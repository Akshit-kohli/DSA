# Egg Dropping Puzzle

## Definition
**What it does:** Standard Dynamic Programming algorithm for Egg Dropping Puzzle.

## Identification (Pehchan)
**When to use it / Signature Trait:** Classic DP.

---

## Information
`Egg Dropping Puzzle` is a classic algorithm in computer science.

## C Implementation

### Array Implementation
```c
#include <stdio.h>
#include <stdlib.h>

int eggDrop(int k, int n) {
    int* dp = (int*)calloc(k + 1, sizeof(int));
    int m = 0;
    while (dp[k] < n) {
        m++;
        for (int i = k; i > 0; i--) {
            dp[i] = dp[i] + dp[i - 1] + 1;
        }
    }
    free(dp);
    return m;
}

int main() {
    printf("Min trials: %d\n", eggDrop(2, 100));
    return 0;
}
```

## Complexity
- **Time Complexity:** O(N^2) or similar depending on states.
- **Space Complexity:** O(N^2) or similar auxiliary space.
