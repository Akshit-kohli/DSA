# Segment Tree Lazy Propagation in C++

## Definition & Identification
- **Definition:** Segment tree with lazy updates to answer range queries and range updates in O(log N).
- **Pehchan (When to use):** Range updates (add, set) and range queries (sum, min, max).

---

## Implementation

**Answer:**
```cpp
#include <iostream>
#include <vector>

using namespace std;

class SegmentTreeLazy {
    int n;
    vector<long long> tree, lazy;

    void build(const vector<int>& arr, int node, int start, int end) {
        if (start == end) {
            tree[node] = arr[start];
            return;
        }
        int mid = (start + end) / 2;
        build(arr, 2 * node, start, mid);
        build(arr, 2 * node + 1, mid + 1, end);
        tree[node] = tree[2 * node] + tree[2 * node + 1];
    }

    void updateRange(int node, int start, int end, int l, int r, long long val) {
        if (lazy[node] != 0) {
            tree[node] += (end - start + 1) * lazy[node];
            if (start != end) {
                lazy[2 * node] += lazy[node];
                lazy[2 * node + 1] += lazy[node];
            }
            lazy[node] = 0;
        }
        if (start > end || start > r || end < l) return;
        if (start >= l && end <= r) {
            tree[node] += (end - start + 1) * val;
            if (start != end) {
                lazy[2 * node] += val;
                lazy[2 * node + 1] += val;
            }
            return;
        }
        int mid = (start + end) / 2;
        updateRange(2 * node, start, mid, l, r, val);
        updateRange(2 * node + 1, mid + 1, end, l, r, val);
        tree[node] = tree[2 * node] + tree[2 * node + 1];
    }

    long long queryRange(int node, int start, int end, int l, int r) {
        if (start > end || start > r || end < l) return 0;
        if (lazy[node] != 0) {
            tree[node] += (end - start + 1) * lazy[node];
            if (start != end) {
                lazy[2 * node] += lazy[node];
                lazy[2 * node + 1] += lazy[node];
            }
            lazy[node] = 0;
        }
        if (start >= l && end <= r) return tree[node];
        int mid = (start + end) / 2;
        long long p1 = queryRange(2 * node, start, mid, l, r);
        long long p2 = queryRange(2 * node + 1, mid + 1, end, l, r);
        return p1 + p2;
    }

public:
    SegmentTreeLazy(const vector<int>& arr) {
        n = arr.size();
        tree.assign(4 * n, 0);
        lazy.assign(4 * n, 0);
        build(arr, 1, 0, n - 1);
    }
    void update(int l, int r, long long val) { updateRange(1, 0, n - 1, l, r, val); }
    long long query(int l, int r) { return queryRange(1, 0, n - 1, l, r); }
};

int main() {
    vector<int> arr = {1, 3, 5, 7, 9, 11};
    SegmentTreeLazy st(arr);
    cout << "Sum(1, 3): " << st.query(1, 3) << endl;
    st.update(1, 5, 10);
    cout << "Sum(1, 3) after update: " << st.query(1, 3) << endl;
    return 0;
}
```
