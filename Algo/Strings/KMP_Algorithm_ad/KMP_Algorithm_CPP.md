# KMP Algorithm in C++

## Definition & Identification
- **Definition:** String matching algorithm that avoids re-evaluating characters by using a prefix array (LPS - Longest Proper Prefix which is also Suffix).
- **Pehchan (When to use):** O(N) string matching; large texts; finding repeating patterns.

---

## String Implementation

**Question:** How would you implement the `KMP Algorithm` on a String in C++?
**Answer:**
```cpp
#include <iostream>
#include <vector>
#include <string>

using namespace std;

// Function to compute LPS array
vector<int> computeLPS(const string& pattern) {
    int m = pattern.length();
    vector<int> lps(m, 0);
    int len = 0;
    int i = 1;

    while (i < m) {
        if (pattern[i] == pattern[len]) {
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
    return lps;
}

// KMP Search
void KMPSearch(const string& text, const string& pattern) {
    int n = text.length();
    int m = pattern.length();

    if (m == 0) return;

    vector<int> lps = computeLPS(pattern);
    int i = 0; // index for text
    int j = 0; // index for pattern

    while (n - i >= m - j) {
        if (pattern[j] == text[i]) {
            j++;
            i++;
        }

        if (j == m) {
            cout << "Pattern found at index " << i - j << endl;
            j = lps[j - 1];
        } else if (i < n && pattern[j] != text[i]) {
            if (j != 0) {
                j = lps[j - 1];
            } else {
                i++;
            }
        }
    }
}

int main() {
    string text = "ABABDABACDABABCABAB";
    string pattern = "ABABCABAB";
    KMPSearch(text, pattern);
    return 0;
}
```

## STL Alternative
If you don't need the specific LPS array property and just want to find a substring, you should use the STL built-in `std::string::find` which is highly optimized.
```cpp
#include <iostream>
#include <string>

using namespace std;

void stlSearch(const string& text, const string& pattern) {
    size_t pos = text.find(pattern);
    while (pos != string::npos) {
        cout << "Pattern found at index " << pos << endl;
        pos = text.find(pattern, pos + 1);
    }
}
```
