# Word Break Problem

## Definition
**What it does:** Standard Dynamic Programming algorithm for Word Break Problem.

## Identification (Pehchan)
**When to use it / Signature Trait:** Classic DP.

---

## Information
`Word Break Problem` is a classic algorithm in computer science.

## C Implementation

### Array Implementation
```c
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdbool.h>

bool wordBreak(char * s, char ** wordDict, int wordDictSize) {
    int len = strlen(s);
    bool* dp = (bool*)calloc(len + 1, sizeof(bool));
    dp[0] = true;
    for (int i = 1; i <= len; i++) {
        for (int j = 0; j < i; j++) {
            if (dp[j]) {
                char temp = s[i];
                s[i] = '\0';
                for (int k = 0; k < wordDictSize; k++) {
                    if (strcmp(&s[j], wordDict[k]) == 0) {
                        dp[i] = true;
                        break;
                    }
                }
                s[i] = temp;
            }
            if (dp[i]) break;
        }
    }
    bool res = dp[len];
    free(dp);
    return res;
}

int main() {
    char s[] = "leetcode";
    char* wordDict[] = {"leet", "code"};
    printf("Word Break possible: %s\n", wordBreak(s, wordDict, 2) ? "Yes" : "No");
    return 0;
}
```

## Complexity
- **Time Complexity:** O(N^2) or similar depending on states.
- **Space Complexity:** O(N^2) or similar auxiliary space.
