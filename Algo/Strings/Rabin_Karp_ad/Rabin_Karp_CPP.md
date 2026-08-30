# Rabin-Karp Algorithm in C++

## Definition & Identification
- **Definition:** A string matching algorithm that uses hashing to find any one of a set of pattern strings in a text. It computes a rolling hash to check matches in O(1) time after O(M) preprocessing.
- **Pehchan (When to use):** Finding multiple patterns; when average case O(N+M) is acceptable.

---

## String Implementation

**Question:** How would you implement the `Rabin-Karp Algorithm` on a String in C++?
**Answer:**
```cpp
#include <iostream>
#include <string>
#include <vector>

using namespace std;

#define d 256 // Number of characters in the input alphabet

void rabinKarpSearch(const string& text, const string& pattern, int q) {
    int m = pattern.length();
    int n = text.length();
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
        p = (d * p + pattern[i]) % q;
        t = (d * t + text[i]) % q;
    }

    // Slide the pattern over text one by one
    for (i = 0; i <= n - m; i++) {
        // Check the hash values of current window of text and pattern
        if (p == t) {
            // Check for characters one by one
            for (j = 0; j < m; j++) {
                if (text[i + j] != pattern[j])
                    break;
            }
            if (j == m)
                cout << "Pattern found at index " << i << endl;
        }

        // Calculate hash value for next window of text
        if (i < n - m) {
            t = (d * (t - text[i] * h) + text[i + m]) % q;
            // We might get negative value of t, converting it to positive
            if (t < 0)
                t = (t + q);
        }
    }
}

int main() {
    string text = "GEEKS FOR GEEKS";
    string pattern = "GEEK";
    // A prime number
    int q = 101;
    rabinKarpSearch(text, pattern, q);
    return 0;
}
```

## STL Alternative
While `std::string::find` is not Rabin-Karp specifically, it is the built-in equivalent for string matching tasks. If rolling hash is explicitly required, a custom implementation as above is necessary.
