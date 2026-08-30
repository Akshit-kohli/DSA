# Z-Algorithm in C++

## Definition & Identification
- **Definition:** A linear time string matching algorithm that builds a Z-array where Z[i] stores the length of the longest substring starting from `text[i]` which is also a prefix of `text`.
- **Pehchan (When to use):** O(N) string matching; when you want a simpler array-based preprocessing (Z-array) compared to KMP's LPS array.

---

## String Implementation

**Question:** How would you implement the `Z-Algorithm` on a String in C++?
**Answer:**
```cpp
#include <iostream>
#include <string>
#include <vector>

using namespace std;

// Fills Z array for given string str[]
void getZarr(string str, vector<int>& Z) {
    int n = str.length();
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

// Z algorithm search
void ZSearch(const string& text, const string& pattern) {
    if (pattern.empty()) return;
    
    // Create concatenated string "P$T"
    string concat = pattern + "$" + text;
    int l = concat.length();

    vector<int> Z(l, 0);
    getZarr(concat, Z);

    // Loop through Z array for matching condition
    for (int i = 0; i < l; ++i) {
        if (Z[i] == pattern.length())
            // index in text is i - pattern.length() - 1
            cout << "Pattern found at index " << i - pattern.length() - 1 << endl;
    }
}

int main() {
    string text = "GEEKS FOR GEEKS";
    string pattern = "GEEK";
    ZSearch(text, pattern);
    return 0;
}
```

## STL Alternative
If the linear time complexity constraint of Z-algorithm is not strictly required for an interview question (e.g. specifically asking to implement Z-array), you should use the STL built-in `std::string::find`.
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
