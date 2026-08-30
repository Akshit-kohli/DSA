# Longest Increasing Subsequence in C++

## Definition & Identification
- **Definition:** Standard Dynamic Programming algorithm for Longest Increasing Subsequence.
- **Pehchan (When to use):** Classic DP.

---

## Array Implementation

**Question:** How would you implement Longest Increasing Subsequence using C++ and its STL?
**Answer:**
```cpp
#include <iostream>
#include <vector>
#include <algorithm>
using namespace std;

int lengthOfLIS(vector<int>& nums) {
    vector<int> tails;
    for (int x : nums) {
        auto it = lower_bound(tails.begin(), tails.end(), x);
        if (it == tails.end()) tails.push_back(x);
        else *it = x;
    }
    return tails.size();
}

int main() {
    vector<int> nums = {10, 9, 2, 5, 3, 7, 101, 18};
    cout << "LIS length: " << lengthOfLIS(nums) << endl;
    return 0;
}
```
