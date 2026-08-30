# Word Break Problem in C++

## Definition & Identification
- **Definition:** Standard Dynamic Programming algorithm for Word Break Problem.
- **Pehchan (When to use):** Classic DP.

---

## Array Implementation

**Question:** How would you implement Word Break Problem using C++ and its STL?
**Answer:**
```cpp
#include <iostream>
#include <vector>
#include <string>
#include <unordered_set>
using namespace std;

bool wordBreak(string s, vector<string>& wordDict) {
    unordered_set<string> dict(wordDict.begin(), wordDict.end());
    vector<bool> dp(s.length() + 1, false);
    dp[0] = true;
    for (int i = 1; i <= s.length(); i++) {
        for (int j = 0; j < i; j++) {
            if (dp[j] && dict.count(s.substr(j, i - j))) {
                dp[i] = true;
                break;
            }
        }
    }
    return dp[s.length()];
}

int main() {
    vector<string> wordDict = {"leet", "code"};
    cout << "Word Break possible: " << (wordBreak("leetcode", wordDict) ? "Yes" : "No") << endl;
    return 0;
}
```
