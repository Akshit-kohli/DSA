# Longest Common Subsequence

## Definition
**What it does:** Standard Dynamic Programming algorithm for Longest Common Subsequence.

## Identification (Pehchan)
**When to use it / Signature Trait:** Classic DP.

---

## Information
`Longest Common Subsequence` is a classic algorithm in computer science.

## C Implementation

### Array Implementation
```c
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

int max(int a, int b) { return (a > b) ? a : b; }

int longestCommonSubsequence(char * text1, char * text2) {
    int m = strlen(text1), n = strlen(text2);
    int* dp = (int*)calloc(n + 1, sizeof(int));
    for (int i = 1; i <= m; ++i) {
        int prev = 0;
        for (int j = 1; j <= n; ++j) {
            int temp = dp[j];
            if (text1[i - 1] == text2[j - 1]) dp[j] = prev + 1;
            else dp[j] = max(dp[j], dp[j - 1]);
            prev = temp;
        }
    }
    int res = dp[n];
    free(dp);
    return res;
}

int main() {
    printf("LCS length: %d\n", longestCommonSubsequence("abcde", "ace"));
    return 0;
}
```

## Complexity
- **Time Complexity:** O(N^2) or similar depending on states.
- **Space Complexity:** O(N^2) or similar auxiliary space.
