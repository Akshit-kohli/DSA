# Convex Hull

## Definition
**What it does:** Finds the smallest convex polygon containing all given points.

## Identification (Pehchan)
**When to use it / Signature Trait:** Computational geometry; collision detection; enclosing shapes.

---

## Information
`Convex Hull` is a classic algorithm in computer science. Here is the implementation using the Monotone Chain algorithm.

## C Implementation

### Array Implementation
```c
#include <stdio.h>
#include <stdlib.h>

typedef struct {
    long long x, y;
} Point;

int compare_points(const void* a, const void* b) {
    Point* p1 = (Point*)a;
    Point* p2 = (Point*)b;
    if (p1->x != p2->x)
        return (p1->x < p2->x) ? -1 : 1;
    return (p1->y < p2->y) ? -1 : (p1->y > p2->y);
}

long long cross_product(Point O, Point A, Point B) {
    return (A.x - O.x) * (B.y - O.y) - (A.y - O.y) * (B.x - O.x);
}

// Returns the number of points in the convex hull
// The hull is stored in the array H
int convex_hull(Point P[], int n, Point H[]) {
    if (n <= 2) {
        for (int i = 0; i < n; i++) H[i] = P[i];
        return n;
    }
    
    qsort(P, n, sizeof(Point), compare_points);
    
    int k = 0;
    // Lower hull
    for (int i = 0; i < n; ++i) {
        while (k >= 2 && cross_product(H[k - 2], H[k - 1], P[i]) <= 0) k--;
        H[k++] = P[i];
    }
    // Upper hull
    for (int i = n - 2, t = k + 1; i >= 0; i--) {
        while (k >= t && cross_product(H[k - 2], H[k - 1], P[i]) <= 0) k--;
        H[k++] = P[i];
    }
    
    return k - 1;
}

int main() {
    Point points[] = {{0, 3}, {1, 1}, {2, 2}, {4, 4}, {0, 0}, {1, 2}, {3, 1}, {3, 3}};
    int n = sizeof(points) / sizeof(points[0]);
    Point* hull = (Point*)malloc(2 * n * sizeof(Point));
    
    int hull_size = convex_hull(points, n, hull);
    
    printf("Convex Hull Points:\n");
    for (int i = 0; i < hull_size; i++) {
        printf("(%lld, %lld)\n", hull[i].x, hull[i].y);
    }
    
    free(hull);
    return 0;
}
```

## Complexity
- **Time Complexity:** O(N log N) for sorting the points, then O(N) to build the hull. Total: O(N log N).
- **Space Complexity:** O(N) auxiliary space to store the hull points.
