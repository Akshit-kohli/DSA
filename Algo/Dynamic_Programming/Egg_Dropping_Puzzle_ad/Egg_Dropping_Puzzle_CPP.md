# Egg Dropping Puzzle in C++

## Definition & Identification
- **Definition:** Standard Dynamic Programming algorithm for Egg Dropping Puzzle.
- **Pehchan (When to use):** Classic DP.

---

## Array Implementation

**Question:** How would you implement Egg Dropping Puzzle using C++ and its STL?
**Answer:**
```cpp
#include <iostream>
#include <vector>
#include <algorithm>
using namespace std;

int eggDrop(int k, int n) {
    vector<int> dp(k + 1, 0);
    int m = 0;
    while (dp[k] < n) {
        m++;
        for (int i = k; i > 0; i--) {
            dp[i] = dp[i] + dp[i - 1] + 1;
        }
    }
    return m;
}

int main() {
    cout << "Min trials: " << eggDrop(2, 100) << endl;
    return 0;
}
```
