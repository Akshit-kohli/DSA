# Segment Tree Lazy Propagation

## Definition
**What it does:** Segment tree with lazy updates to answer range queries and range updates in O(log N).

## Identification (Pehchan)
**When to use it / Signature Trait:** Range updates and range queries.

---

## C Implementation

### Array Implementation
```c
#include <stdio.h>
#include <stdlib.h>

#define MAXN 100000

long long tree[4 * MAXN];
long long lazy[4 * MAXN];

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

int main() {
    int n = 6;
    int arr[] = {1, 3, 5, 7, 9, 11};
    for(int i = 0; i < n; i++) updateRange(1, 0, n - 1, i, i, arr[i]);
    printf("Sum of range 1 to 3: %lld\n", queryRange(1, 0, n - 1, 1, 3));
    updateRange(1, 0, n - 1, 1, 5, 10);
    printf("Sum of range 1 to 3 after update: %lld\n", queryRange(1, 0, n - 1, 1, 3));
    return 0;
}
```
