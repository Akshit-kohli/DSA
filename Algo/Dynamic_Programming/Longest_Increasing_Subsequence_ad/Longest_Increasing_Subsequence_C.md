# Longest Increasing Subsequence

## Definition
**What it does:** Standard Dynamic Programming algorithm for Longest Increasing Subsequence.

## Identification (Pehchan)
**When to use it / Signature Trait:** Classic DP.

---

## Information
`Longest Increasing Subsequence` is a classic algorithm in computer science.

## C Implementation

### Array Implementation
```c
#include <stdio.h>
#include <stdlib.h>

int lengthOfLIS(int* nums, int numsSize) {
    if(numsSize == 0) return 0;
    int* tails = (int*)malloc(numsSize * sizeof(int));
    int size = 0;
    for (int i = 0; i < numsSize; i++) {
        int x = nums[i];
        int i_val = 0, j_val = size;
        while (i_val != j_val) {
            int m = (i_val + j_val) / 2;
            if (tails[m] < x) i_val = m + 1;
            else j_val = m;
        }
        tails[i_val] = x;
        if (i_val == size) ++size;
    }
    free(tails);
    return size;
}

int main() {
    int nums[] = {10, 9, 2, 5, 3, 7, 101, 18};
    int n = sizeof(nums) / sizeof(nums[0]);
    printf("LIS length: %d\n", lengthOfLIS(nums, n));
    return 0;
}
```

## Complexity
- **Time Complexity:** O(N^2) or similar depending on states.
- **Space Complexity:** O(N^2) or similar auxiliary space.
