# Z-Algorithm

## Definition
**What it does:** A linear time string matching algorithm that builds a Z-array. The Z-array stores the length of the longest substring starting from index i which is also a prefix of the string.

## Identification (Pehchan)
**When to use it / Signature Trait:** Exact string matching in O(N+M) time. Very effective for competitive programming and places where concatenating pattern and text `P$T` is practical.

---

## C Implementation

### String Implementation
```c
#include <stdio.h>
#include <string.h>
#include <stdlib.h>

void getZarr(char* str, int* Z, int n) {
    int L = 0, R = 0;
    for (int i = 1; i < n; i++) {
        if (i > R) {
            L = R = i;
            while (R < n && str[R - L] == str[R])
                R++;
            Z[i] = R - L;
            R--;
        } else {
            int k = i - L;
            if (Z[k] < R - i + 1)
                Z[i] = Z[k];
            else {
                L = i;
                while (R < n && str[R - L] == str[R])
                    R++;
                Z[i] = R - L;
                R--;
            }
        }
    }
}

void ZSearch(char* pat, char* txt) {
    int m = strlen(pat);
    int n = strlen(txt);
    
    if (m == 0) return;

    // Create concatenated string "P$T"
    int l = m + n + 1;
    char* concat = (char*)malloc(l + 1);
    strcpy(concat, pat);
    strcat(concat, "$");
    strcat(concat, txt);

    int* Z = (int*)calloc(l, sizeof(int));
    getZarr(concat, Z, l);

    for (int i = 0; i < l; i++) {
        if (Z[i] == m) {
            // index in text is i - m - 1
            printf("Pattern found at index %d\n", i - m - 1);
        }
    }
    
    free(concat);
    free(Z);
}

int main() {
    char txt[] = "GEEKS FOR GEEKS";
    char pat[] = "GEEK";
    ZSearch(pat, txt);
    return 0;
}
```

## Complexity
- **Time Complexity:** O(N + M) where N is length of text and M is length of pattern.
- **Space Complexity:** O(N + M) auxiliary space for the concatenated string and Z-array.

## Positives and Negatives
### Positives:
- Guarantees worst-case O(N+M) time complexity.
- Often considered simpler to understand and code than KMP's LPS logic.

### Negatives:
- Requires O(N+M) extra space which can be an issue for very large texts compared to KMP which only needs O(M) extra space.
