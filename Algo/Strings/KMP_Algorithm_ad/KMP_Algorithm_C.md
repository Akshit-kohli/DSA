# KMP Algorithm

## Definition
**What it does:** String matching algorithm that avoids re-evaluating characters by using a prefix array (LPS).

## Identification (Pehchan)
**When to use it / Signature Trait:** O(N) string matching; large texts; finding repeating patterns.

---

## C Implementation

### String Implementation
```c
#include <stdio.h>
#include <string.h>
#include <stdlib.h>

void computeLPSArray(char* pat, int m, int* lps) {
    int len = 0;
    lps[0] = 0; 
    int i = 1;

    while (i < m) {
        if (pat[i] == pat[len]) {
            len++;
            lps[i] = len;
            i++;
        } else {
            if (len != 0) {
                len = lps[len - 1];
            } else {
                lps[i] = 0;
                i++;
            }
        }
    }
}

void KMPSearch(char* pat, char* txt) {
    int m = strlen(pat);
    int n = strlen(txt);
    
    if (m == 0) return;

    int* lps = (int*)malloc(sizeof(int) * m);
    computeLPSArray(pat, m, lps);

    int i = 0; 
    int j = 0; 
    while ((n - i) >= (m - j)) {
        if (pat[j] == txt[i]) {
            j++;
            i++;
        }

        if (j == m) {
            printf("Pattern found at index %d\n", i - j);
            j = lps[j - 1];
        } else if (i < n && pat[j] != txt[i]) {
            if (j != 0) {
                j = lps[j - 1];
            } else {
                i++;
            }
        }
    }
    free(lps);
}

int main() {
    char txt[] = "ABABDABACDABABCABAB";
    char pat[] = "ABABCABAB";
    KMPSearch(pat, txt);
    return 0;
}
```

## Complexity
- **Time Complexity:** O(N + M) where N is length of text and M is length of pattern.
- **Space Complexity:** O(M) auxiliary space for LPS array.

## Positives and Negatives
### Positives:
- Guarantees worst-case O(N+M) time complexity.
- Avoids backing up the text pointer, useful for streaming text.

### Negatives:
- Requires O(M) extra space.
- Slightly slower in practice than algorithms like Boyer-Moore on standard texts due to more complex inner loop logic.
