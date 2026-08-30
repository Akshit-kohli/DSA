# Naive String Matching Algorithm

## Definition
**What it does:** The simplest string matching algorithm that checks for the pattern at every possible starting position in the text.

## Identification (Pehchan)
**When to use it / Signature Trait:** Short texts/patterns; when simplicity is preferred over performance.

---

## C Implementation

### String Implementation
```c
#include <stdio.h>
#include <string.h>

void naiveSearch(char* pat, char* txt) {
    int m = strlen(pat);
    int n = strlen(txt);

    if (m == 0) return;

    for (int i = 0; i <= n - m; i++) {
        int j;
        
        // Check for pattern match starting at index i
        for (j = 0; j < m; j++) {
            if (txt[i + j] != pat[j])
                break;
        }

        if (j == m) {
            printf("Pattern found at index %d\n", i);
        }
    }
}

int main() {
    char txt[] = "AABAACAADAABAABA";
    char pat[] = "AABA";
    naiveSearch(pat, txt);
    return 0;
}
```

## Complexity
- **Time Complexity:** O((N - M + 1) * M) worst-case time complexity, where N is text length and M is pattern length.
- **Space Complexity:** O(1) auxiliary space.

## Positives and Negatives
### Positives:
- Extremely simple to understand and implement.
- Requires no preprocessing of the pattern or text.
- O(1) extra space.

### Negatives:
- Inefficient for large texts and patterns.
- Worst-case time complexity is O(N*M).
