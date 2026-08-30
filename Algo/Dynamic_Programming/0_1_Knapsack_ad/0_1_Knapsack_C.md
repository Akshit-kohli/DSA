# 0 1 Knapsack

## Definition
**What it does:** Standard Dynamic Programming algorithm for 0 1 Knapsack.

## Identification (Pehchan)
**When to use it / Signature Trait:** Classic DP.

---

## Information
`0 1 Knapsack` is a classic algorithm in computer science.

## C Implementation

### Array Implementation
```c
#include <stdio.h>
#include <stdlib.h>

int max(int a, int b) { return (a > b) ? a : b; }

int knapsack(int W, int wt[], int val[], int n) {
    int *dp = (int*)calloc(W + 1, sizeof(int));
    for (int i = 0; i < n; i++) {
        for (int w = W; w >= wt[i]; w--) {
            dp[w] = max(dp[w], dp[w - wt[i]] + val[i]);
        }
    }
    int res = dp[W];
    free(dp);
    return res;
}

int main() {
    int val[] = {60, 100, 120};
    int wt[] = {10, 20, 30};
    int W = 50;
    int n = sizeof(val) / sizeof(val[0]);
    printf("Max value: %d\n", knapsack(W, wt, val, n));
    return 0;
}
```

## Complexity
- **Time Complexity:** O(N^2) or similar depending on states.
- **Space Complexity:** O(N^2) or similar auxiliary space.
