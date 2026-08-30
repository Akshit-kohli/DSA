# Naive String Matching Algorithm in C++

## Definition & Identification
- **Definition:** The simplest string matching algorithm that checks for the pattern at every possible starting position in the text.
- **Pehchan (When to use):** Short texts/patterns; when a simple and easy-to-understand implementation is needed.

---

## String Implementation

**Question:** How would you implement `Naive String Matching` on a String in C++?
**Answer:**
```cpp
#include <iostream>
#include <string>

using namespace std;

void naiveSearch(const string& text, const string& pattern) {
    int n = text.length();
    int m = pattern.length();

    if (m == 0) return;

    for (int i = 0; i <= n - m; i++) {
        int j = 0;
        
        // Check for pattern match starting at index i
        while (j < m && text[i + j] == pattern[j]) {
            j++;
        }

        if (j == m) {
            cout << "Pattern found at index " << i << endl;
        }
    }
}

int main() {
    string text = "AABAACAADAABAABA";
    string pattern = "AABA";
    naiveSearch(text, pattern);
    return 0;
}
```

## STL Alternative (Built-in)
For Naive String Matching, the most efficient and standard way in C++ is to use `std::string::find`.
```cpp
#include <iostream>
#include <string>

using namespace std;

void stlSearch(const string& text, const string& pattern) {
    size_t pos = text.find(pattern);
    while (pos != string::npos) {
        cout << "Pattern found at index " << pos << endl;
        pos = text.find(pattern, pos + 1); // search for next occurrence
    }
}
```
