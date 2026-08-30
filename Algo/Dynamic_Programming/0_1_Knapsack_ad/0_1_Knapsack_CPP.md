# 0 1 Knapsack in C++

## Definition & Identification
- **Definition:** Standard Dynamic Programming algorithm for 0 1 Knapsack.
- **Pehchan (When to use):** Classic DP.

---

## Array Implementation

**Question:** How would you implement 0 1 Knapsack using C++ and its STL?
**Answer:**
```cpp
#include <iostream>
#include <vector>
#include <algorithm>
using namespace std;

int knapsack(int W, const vector<int>& wt, const vector<int>& val) {
    int n = wt.size();
    vector<int> dp(W + 1, 0);
    for(int i = 0; i < n; ++i) {
        for(int w = W; w >= wt[i]; --w) {
            dp[w] = max(dp[w], dp[w - wt[i]] + val[i]);
        }
    }
    return dp[W];
}

int main() {
    vector<int> val = {60, 100, 120};
    vector<int> wt = {10, 20, 30};
    int W = 50;
    cout << "Max value: " << knapsack(W, wt, val) << endl;
    return 0;
}
```
