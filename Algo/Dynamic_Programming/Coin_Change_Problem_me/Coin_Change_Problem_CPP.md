# Coin Change Problem in C++

## Definition & Identification
- **Definition:** Standard Dynamic Programming algorithm for Coin Change Problem.
- **Pehchan (When to use):** Classic DP.

---

## Array Implementation

**Question:** How would you implement Coin Change Problem using C++ and its STL?
**Answer:**
```cpp
#include <iostream>
#include <vector>
#include <algorithm>
using namespace std;

int coinChange(vector<int>& coins, int amount) {
    vector<int> dp(amount + 1, amount + 1);
    dp[0] = 0;
    for(int c : coins) {
        for(int i = c; i <= amount; ++i) {
            dp[i] = min(dp[i], dp[i - c] + 1);
        }
    }
    return dp[amount] > amount ? -1 : dp[amount];
}

int main() {
    vector<int> coins = {1, 2, 5};
    int amount = 11;
    cout << "Min coins: " << coinChange(coins, amount) << endl;
    return 0;
}
```
