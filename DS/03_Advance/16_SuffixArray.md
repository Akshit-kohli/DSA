# Suffix Array (+ Suffix Tree concept)

## What it is
A **Suffix Array** is a sorted array of all suffixes of a string, storing
just their starting indices (not the full substrings, to save space).

Given `text = "banana"`, its suffixes are:
```
0: banana
1: anana
2: nana
3: ana
4: na
5: a
```
Sorted alphabetically, the Suffix Array stores just the starting index of
each suffix in sorted order:
```
Suffix Array = [5, 3, 1, 0, 4, 2]
(a, ana, anana, banana, na, nana)
```

## Real world analogy
An index at the back of a textbook, but instead of indexing whole words,
it indexes every possible "starting point going forward" in the text —
letting you binary-search for any substring instantly.

## Why not just store the substrings?
Storing every suffix as its own string would take O(n²) space (since suffix
0 has length n, suffix 1 has length n-1, etc.). Storing just the starting
**index** into the original string takes O(n) space — the array only ever
holds n integers.

## Core Operations
1. **Build** — generate all suffixes, sort them, keep only their start indices.
2. **Search substring** — binary search over the sorted suffix array, since
   sorted suffixes let you compare prefixes just like a sorted word list.
3. **LCP Array** (Longest Common Prefix) — often built alongside; stores how
   many characters two adjacent suffixes in the sorted array share. Useful
   for finding repeated substrings.

## Time Complexity
| Operation | Naive Build | Optimized Build (not implemented here) |
|-----------|----------------|---------------------------------------------|
| Build      | O(n² log n) (sort n suffixes, each comparison up to O(n)) | O(n log n) using rank-doubling, or O(n) with DC3/SA-IS |
| Search substring | O(m log n) (m = pattern length, binary search) | same |

This file uses the **naive approach** (sort strings directly) because it's
the clearest way to understand WHAT a suffix array is. The O(n log n)
rank-doubling method is an algorithmic optimization on top of this same
structure — the underlying data structure concept doesn't change.

## Space Complexity
O(n) for the suffix array itself (just integers), though the naive build
temporarily handles full suffix strings, which costs O(n²) space during
construction only.

## Suffix Tree (related structure, brief concept)
A **Suffix Tree** stores the same suffixes but as a compressed trie —
common prefixes share tree paths, similar to how a Trie shares prefixes
between words. It supports substring search in O(m) (just m = pattern
length, independent of text size) but is significantly more complex to
build (Ukkonen's algorithm builds it in O(n)) and uses more memory in
practice. A Suffix Array + LCP Array together can answer most of the same
queries with a smaller memory footprint, which is why Suffix Arrays are
more commonly used in practice despite Suffix Trees being asymptotically
faster for some queries.

## Where it's used
- Full-text search engines.
- Bioinformatics (DNA sequence matching, finding repeated genome segments).
- Data compression (e.g. Burrows-Wheeler Transform, used in bzip2).
- Plagiarism detection (finding longest common substrings between documents).

## When to use
Whenever you need to answer MANY substring-search or repeated-substring
queries on the SAME text — the one-time O(n² log n) or O(n log n) build
cost pays off across repeated fast queries, unlike re-scanning the text
from scratch every time.


## C++ Implementation

```cpp
// =============================================================
// SUFFIX ARRAY - naive build (sort all suffixes) + binary search
// for substrings. Naive on purpose: clearest way to see the
// STRUCTURE itself before layering algorithmic speedups on top.
// =============================================================
#include <iostream>
#include <vector>
#include <algorithm>
#include <string>
using namespace std;

class SuffixArray {
private:
    string text;
    vector<int> suffixArr; // suffixArr[i] = starting index of the i-th
                            // suffix in SORTED order

public:
    SuffixArray(string inputText) {
        text = inputText;
        build();
    }

    // O(n^2 log n): create n suffixes (each up to length n), then sort
    // them using the string comparisons the STL already gives us.
    // We only keep the STARTING INDEX of each suffix, not the full string,
    // which is what keeps the final array itself at O(n) space.
    void build() {
        int n = text.length();
        vector<int> indices(n);
        for (int i = 0; i < n; i++) {
            indices[i] = i; // index i represents the suffix text[i..n-1]
        }

        // sort indices by comparing the ACTUAL suffix strings they represent
        sort(indices.begin(), indices.end(), [&](int a, int b) {
            return text.substr(a) < text.substr(b); // lexicographic compare
        });

        suffixArr = indices;
    }

    void printSuffixArray() {
        cout << "Suffix Array for \"" << text << "\":\n";
        for (int idx : suffixArr) {
            cout << "  index " << idx << ": " << text.substr(idx) << "\n";
        }
    }

    // Binary search for a pattern using the sorted suffix array.
    // Works because sorted suffixes behave like a sorted dictionary —
    // if the pattern exists, it must be a PREFIX of some suffix, and
    // that suffix sits at one contiguous position in the sorted order.
    bool search(string pattern) {
        int left = 0, right = suffixArr.size() - 1;

        while (left <= right) {
            int mid = (left + right) / 2;
            string suffix = text.substr(suffixArr[mid]);

            // compare only the first `pattern.length()` characters of
            // the suffix against the pattern
            string prefixOfSuffix = suffix.substr(0, min(pattern.length(), suffix.length()));

            if (prefixOfSuffix == pattern) {
                return true; // found a suffix starting with our pattern
            } else if (prefixOfSuffix < pattern) {
                left = mid + 1; // pattern is lexicographically further right
            } else {
                right = mid - 1;
            }
        }
        return false;
    }

    // LCP (Longest Common Prefix) between two adjacent sorted suffixes.
    // Useful for finding repeated substrings - adjacent suffixes in
    // sorted order are the most likely to share long prefixes.
    int longestCommonPrefix(string a, string b) {
        int len = 0;
        int minLen = min(a.length(), b.length());
        while (len < minLen && a[len] == b[len]) {
            len++;
        }
        return len;
    }

    void printLCPArray() {
        cout << "\nLCP between adjacent sorted suffixes:\n";
        for (int i = 1; i < (int)suffixArr.size(); i++) {
            string prevSuffix = text.substr(suffixArr[i - 1]);
            string currSuffix = text.substr(suffixArr[i]);
            int lcp = longestCommonPrefix(prevSuffix, currSuffix);
            cout << "  LCP(\"" << prevSuffix << "\", \"" << currSuffix << "\") = " << lcp << "\n";
        }
    }
};

int main() {
    SuffixArray sa("banana");

    sa.printSuffixArray();

    cout << "\nSearch \"ana\": " << (sa.search("ana") ? "Found" : "Not Found") << "\n";
    cout << "Search \"xyz\": " << (sa.search("xyz") ? "Found" : "Not Found") << "\n";
    cout << "Search \"ban\": " << (sa.search("ban") ? "Found" : "Not Found") << "\n";

    sa.printLCPArray();

    return 0;
}

```

## 🔬 Hardware, Networking & OS Deep Dive

### 1. Pointer Aliasing and Instruction Level Parallelism (ILP)
Advanced data structures heavily rely on traversing pointers or indices. However, if the compiler cannot mathematically prove that two pointers will never point to the same memory block, it disables **Instruction Level Parallelism (ILP)**. It forces the CPU to execute instructions sequentially instead of simultaneously across its multiple Execution Units (ALUs). Writing data structures with strict `__restrict` pointers or index-based flat arrays guarantees maximum IPC (Instructions Per Clock).

### 2. Virtual Memory Fragmentation & The MMU
When advanced structures allocate and deallocate dynamically sized blocks (like nodes in a Trie or Skip List), the heap becomes a Swiss cheese of free and used blocks. While the OS Virtual Memory maps these fragmented physical pages into seemingly contiguous virtual space, the background CPU MMU (Memory Management Unit) works overtime walking Page Tables. Advanced C++ architectures pre-allocate a massive monolithic slab of virtual memory at startup (`mmap` with `MAP_ANONYMOUS`) and manage it internally to completely eliminate OS-level fragmentation.

## 👑 Masterclass: Security, Scaling & Metaprogramming

### 1. 🌍 Distributed Systems: CRDTs (Conflict-Free Replicated Data Types)
When multiple people edit a Google Doc offline and reconnect, how does the server merge the changes without locking or overwriting data? They use **CRDTs**. These are highly specialized data structures (often complex trees or graphs) mathematically designed so that concurrent operations are commutative. No matter what order the network delivers the packets from different users, every node's data structure ultimately converges to the exact same state without central coordination.

### 2. 🛡️ Security: Memory Leaks & OOM Kills
Advanced structures with complex pointer logic (like Tries or Skip Lists) are prone to memory leaks if custom destructors fail to traverse all paths correctly during an exception throw. In a server environment, a leak of just a few kilobytes per request will silently consume all RAM over days or weeks. The Linux kernel's **OOM (Out-Of-Memory) Killer** will brutally terminate the process without warning, leading to catastrophic downtime. Modern systems mandate RAII (Resource Acquisition Is Initialization) and Smart Pointers to mathematically guarantee memory cleanup.
