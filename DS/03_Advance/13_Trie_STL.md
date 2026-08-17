# C++ Implementation: Trie (Prefix Tree)

## Is there a built-in STL?
**No.** C++ does not have a built-in Trie structure.

## How do we use C++ STL to build it?
A Trie is built using a custom `struct Node`. Inside that node, we need a way to store pointers to children (e.g., the next character in a string).
There are two common ways to handle the children in C++:

1. **`std::array<Node*, 26>`**: Use a fixed-size array if you know the strings only contain lowercase English letters ('a' - 'z'). It provides blazing fast $O(1)$ lookups with slightly higher memory usage.
2. **`std::unordered_map<char, Node*>`**: Use a hash map if the characters can be any ASCII/Unicode character. It saves memory for sparse nodes but adds a slight overhead due to hashing.

## Standard C++ Blueprint (Using `std::array`)
```cpp
#include <string>
#include <array>

struct TrieNode {
    // Array of 26 pointers, one for each letter. Initialized to nullptr.
    std::array<TrieNode*, 26> children{nullptr};
    bool isEndOfWord = false;
};

class Trie {
    TrieNode* root;

public:
    Trie() {
        root = new TrieNode();
    }

    void insert(const std::string& word) {
        TrieNode* curr = root;
        for (char c : word) {
            int index = c - 'a'; // Convert 'a'-'z' to 0-25
            if (curr->children[index] == nullptr) {
                curr->children[index] = new TrieNode();
            }
            curr = curr->children[index];
        }
        curr->isEndOfWord = true;
    }

    bool search(const std::string& word) {
        TrieNode* curr = root;
        for (char c : word) {
            int index = c - 'a';
            if (curr->children[index] == nullptr) {
                return false;
            }
            curr = curr->children[index];
        }
        return curr->isEndOfWord;
    }
};
```
