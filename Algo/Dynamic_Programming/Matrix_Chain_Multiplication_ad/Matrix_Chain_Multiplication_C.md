# Matrix Chain Multiplication

## Definition
**What it does:** Standard Dynamic Programming algorithm for Matrix Chain Multiplication.

## Identification (Pehchan)
**When to use it / Signature Trait:** Classic DP.

---

## Information
`Matrix Chain Multiplication` is a classic algorithm in computer science.

## C Implementation

### Array Implementation
```c
#include <stdio.h>
#include <stdlib.h>
#include <limits.h>

int matrixChainOrder(int p[], int n) {
    int** dp = (int**)malloc(n * sizeof(int*));
    for (int i = 0; i < n; i++) dp[i] = (int*)calloc(n, sizeof(int));
    
    for (int L = 2; L < n; L++) {
        for (int i = 1; i < n - L + 1; i++) {
            int j = i + L - 1;
            dp[i][j] = INT_MAX;
            for (int k = i; k <= j - 1; k++) {
                int q = dp[i][k] + dp[k + 1][j] + p[i - 1] * p[k] * p[j];
                if (q < dp[i][j]) dp[i][j] = q;
            }
        }
    }
    int res = dp[1][n - 1];
    for (int i = 0; i < n; i++) free(dp[i]);
    free(dp);
    return res;
}

int main() {
    int arr[] = {1, 2, 3, 4};
    int n = sizeof(arr) / sizeof(arr[0]);
    printf("Min multiplications: %d\n", matrixChainOrder(arr, n));
    return 0;
}
```

## Complexity
- **Time Complexity:** O(N^2) or similar depending on states.
- **Space Complexity:** O(N^2) or similar auxiliary space.
