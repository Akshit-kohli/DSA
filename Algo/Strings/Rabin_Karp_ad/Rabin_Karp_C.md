# Rabin-Karp Algorithm

## Definition
**What it does:** A string matching algorithm that uses a rolling hash to quickly filter out mismatching windows before doing a full character-by-character comparison.

## Identification (Pehchan)
**When to use it / Signature Trait:** Average case O(N+M) string matching; useful for finding multiple occurrences or multiple patterns (like in plagiarism detection).

---

## C Implementation

### String Implementation
```c
#include <stdio.h>
#include <string.h>

#define d 256

void rabinKarpSearch(char* pat, char* txt, int q) {
    int m = strlen(pat);
    int n = strlen(txt);
    int i, j;
    int p = 0; // hash value for pattern
    int t = 0; // hash value for text
    int h = 1;

    if (m == 0 || n < m) return;

    // The value of h would be "pow(d, m-1)%q"
    for (i = 0; i < m - 1; i++)
        h = (h * d) % q;

    // Calculate the hash value of pattern and first window of text
    for (i = 0; i < m; i++) {
        p = (d * p + pat[i]) % q;
        t = (d * t + txt[i]) % q;
    }

    for (i = 0; i <= n - m; i++) {
        if (p == t) {
            // Check for characters one by one
            for (j = 0; j < m; j++) {
                if (txt[i + j] != pat[j])
                    break;
            }
            if (j == m)
                printf("Pattern found at index %d\n", i);
        }

        // Calculate hash value for next window of text
        if (i < n - m) {
            t = (d * (t - txt[i] * h) + txt[i + m]) % q;
            // We might get negative value of t, converting it to positive
            if (t < 0)
                t = (t + q);
        }
    }
}

int main() {
    char txt[] = "GEEKS FOR GEEKS";
    char pat[] = "GEEK";
    // A prime number
    int q = 101; 
    rabinKarpSearch(pat, txt, q);
    return 0;
}
```

## Complexity
- **Time Complexity:** 
  - Average and Best case: O(N + M)
  - Worst case: O(N * M) (when spurious hits occur frequently)
- **Space Complexity:** O(1) auxiliary space.

## Positives and Negatives
### Positives:
- Can be easily extended to search for multiple patterns simultaneously.
- Very effective for multi-pattern matching algorithms (e.g., Aho-Corasick or Bloom filter variants).

### Negatives:
- Worst-case time complexity is O(N * M).
- The hashing function involves modulo arithmetic, which can be relatively slow compared to direct character comparisons if not optimized.
