# C++ STL: Red-Black Tree (`std::map` / `std::set`)

## What is it?
A Red-Black Tree is a self-balancing Binary Search Tree. 
In C++, the STL **already uses a Red-Black Tree** to implement `std::map` and `std::set`.

So if you are asked to "use a Red-Black tree" in C++, you just use `std::set` (for unique items) or `std::map` (for key-value pairs).

## Why does C++ use Red-Black Trees specifically?
There are other self-balancing trees like AVL Trees. Why Red-Black?
1. **Less strict balancing:** AVL trees are perfectly balanced, meaning they have to do a lot of "rotations" every time you insert or delete an item. Red-Black trees are slightly less balanced, meaning insertions and deletions are faster (fewer rotations), while search time remains $O(\log N)$.
2. C++ prioritizes fast inserts/deletes for its standard library maps.

*(See the `07_BST_STL.md` in the Medium folder for the exact functions and usage of `std::map` and `std::set`, because they are the same thing!)*
