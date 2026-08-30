# Activity Selection in C++

## Definition & Identification
- **Definition:** Selects the maximum number of non-overlapping activities.
- **Pehchan (When to use):** Greedy scheduling; maximizing tasks completed.

---

## Array Implementation

**Question:** How would you implement or utilize `Activity Selection` on an Array using C++ and its STL?
**Answer:**
```cpp
#include <iostream>
#include <vector>
#include <algorithm>

using namespace std;

struct Activity {
    int start, end;
};

bool compareActivity(Activity a, Activity b) {
    return a.end < b.end;
}

void run_Activity_Selection_Array() {
    vector<Activity> activities = {{5, 9}, {1, 2}, {3, 4}, {0, 6}, {5, 7}, {8, 9}};
    
    sort(activities.begin(), activities.end(), compareActivity);
    
    cout << "Selected Activities (Array): \n";
    int i = 0;
    cout << "(" << activities[i].start << ", " << activities[i].end << ")\n";
    
    for (int j = 1; j < activities.size(); j++) {
        if (activities[j].start >= activities[i].end) {
            cout << "(" << activities[j].start << ", " << activities[j].end << ")\n";
            i = j;
        }
    }
}

int main() {
    run_Activity_Selection_Array();
    return 0;
}
```

## Linked List Implementation

**Question:** How can `Activity Selection` be adapted for a Linked List data structure in C++?
**Answer:**
```cpp
#include <iostream>
#include <list>

using namespace std;

struct Activity {
    int start, end;
};

bool compareActivity(const Activity& a, const Activity& b) {
    return a.end < b.end;
}

void run_Activity_Selection_LinkedList() {
    list<Activity> activities = {{5, 9}, {1, 2}, {3, 4}, {0, 6}, {5, 7}, {8, 9}};
    
    activities.sort(compareActivity);
    
    cout << "Selected Activities (Linked List): \n";
    auto it = activities.begin();
    cout << "(" << it->start << ", " << it->end << ")\n";
    
    auto prev = it;
    ++it;
    for (; it != activities.end(); ++it) {
        if (it->start >= prev->end) {
            cout << "(" << it->start << ", " << it->end << ")\n";
            prev = it;
        }
    }
}
```

## Tree Implementation

**Question:** Demonstrate `Activity Selection` operating on a Tree structure using C++.
**Answer:**
```cpp
#include <iostream>
#include <set>

using namespace std;

struct Activity {
    int start, end;
    bool operator<(const Activity& other) const {
        if (end == other.end) return start < other.start;
        return end < other.end;
    }
};

void run_Activity_Selection_Tree() {
    // Automatically sorts by end time due to custom operator<
    set<Activity> activities = {{5, 9}, {1, 2}, {3, 4}, {0, 6}, {5, 7}, {8, 9}};
    
    cout << "Selected Activities (Tree): \n";
    auto it = activities.begin();
    if (it == activities.end()) return;
    
    cout << "(" << it->start << ", " << it->end << ")\n";
    auto prev = it;
    ++it;
    
    for (; it != activities.end(); ++it) {
        if (it->start >= prev->end) {
            cout << "(" << it->start << ", " << it->end << ")\n";
            prev = it;
        }
    }
}
```
