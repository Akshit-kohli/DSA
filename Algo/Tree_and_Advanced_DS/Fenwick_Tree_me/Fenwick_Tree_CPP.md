# Fenwick Tree (Binary Indexed Tree) in C++

## Definition & Identification
- **Definition:** Also called Binary Indexed Tree; efficiently updates elements and calculates prefix sums.
- **Pehchan (When to use):** Dynamic prefix sums; O(log N) updates and queries.

---

## Array Implementation

**Question:** How would you implement or utilize `Fenwick Tree` on an Array using C++?
**Answer:**
```cpp
#include <iostream>
#include <vector>

using namespace std;

class FenwickTree {
private:
    vector<int> bit;
    int n;

public:
    FenwickTree(int n) {
        this->n = n;
        bit.assign(n + 1, 0);
    }

    FenwickTree(const vector<int>& a) : FenwickTree(a.size()) {
        for (size_t i = 0; i < a.size(); i++)
            add(i, a[i]);
    }

    void add(int idx, int delta) {
        for (++idx; idx <= n; idx += idx & -idx)
            bit[idx] += delta;
    }

    int query(int idx) {
        int sum = 0;
        for (++idx; idx > 0; idx -= idx & -idx)
            sum += bit[idx];
        return sum;
    }

    int query(int l, int r) {
        return query(r) - query(l - 1);
    }
};

int main() {
    vector<int> data = {4, 2, 9, 1, 5};
    FenwickTree ft(data);
    cout << "Sum(0..2): " << ft.query(0, 2) << endl; // 4+2+9 = 15
    ft.add(1, 3); // data[1] becomes 5
    cout << "Sum(0..2) after update: " << ft.query(0, 2) << endl; // 4+5+9 = 18
    return 0;
}
```
