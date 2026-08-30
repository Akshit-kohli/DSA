# Fenwick Tree

## Definition
**What it does:** Also called Binary Indexed Tree; efficiently updates elements and calculates prefix sums.

## Identification (Pehchan)
**When to use it / Signature Trait:** Dynamic prefix sums; O(log N) updates and queries.

---

## C Implementation

### Array Implementation
```c
#include <stdio.h>
#include <stdlib.h>

void add(int bit[], int n, int idx, int val) {
    for (++idx; idx <= n; idx += idx & -idx)
        bit[idx] += val;
}

int query(int bit[], int idx) {
    int sum = 0;
    for (++idx; idx > 0; idx -= idx & -idx)
        sum += bit[idx];
    return sum;
}

int range_query(int bit[], int l, int r) {
    return query(bit, r) - query(bit, l - 1);
}

int main() {
    int arr[] = {10, 20, 30, 40, 50};
    int n = sizeof(arr)/sizeof(arr[0]);
    
    int *bit = (int*)calloc(n + 1, sizeof(int));
    for (int i = 0; i < n; i++) {
        add(bit, n, i, arr[i]);
    }
    
    printf("Sum of range 1 to 3: %d\n", range_query(bit, 1, 3));
    add(bit, n, 2, 5); // arr[2] += 5
    printf("Sum of range 1 to 3 after update: %d\n", range_query(bit, 1, 3));
    
    free(bit);
    return 0;
}
```
