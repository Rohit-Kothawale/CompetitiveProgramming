This doc contains array problems falls under same patterns.

I think this is an excellent approach. Most beginners (and even many experienced developers) solve problems in random order. Competitive programmers instead **master one pattern at a time**.

For arrays, there are only about **10–12 fundamental patterns**. If you master these, you'll be able to solve a huge percentage of array questions on platforms like LeetCode.

---

# 📘 Array Roadmap

## Pattern 1: Basic Array Traversal

**Goal:** Learn how to iterate, count, search, and simulate.

### Problems to practice

1. Linear Search
2. Find Maximum Element
3. Find Minimum Element
4. Second Largest Element
5. Check if Array is Sorted
6. Count Even/Odd Numbers
7. Sum of Array
8. Running Sum of 1D Array
9. Find Pivot Index
10. Richest Customer Wealth

**What you'll learn**

* for loops
* indexing
* simulation
* basic thinking

---

# Pattern 2: Fast & Slow Pointers (Overwrite Pattern)

**Idea**

One pointer reads.

One pointer writes.

Used whenever elements need to be removed or compressed.

### Problems

1. Remove Element
2. Remove Duplicates from Sorted Array
3. Remove Duplicates II
4. Move Zeroes
5. Apply Operations to an Array
6. Duplicate Zeros
7. Merge Sorted Array

**Learn**

* overwrite
* write index
* in-place modification

---

# Pattern 3: Opposite-End Two Pointers

One pointer starts left.

One starts right.

### Problems

1. Two Sum II
2. Reverse String
3. Valid Palindrome
4. Squares of a Sorted Array
5. Container With Most Water
6. Boats to Save People
7. 3Sum
8. 4Sum

**Learn**

* shrinking search space
* sorted arrays
* pair finding

---

# Pattern 4: Sliding Window (Fixed Size)

Window size never changes.

### Problems

1. Maximum Average Subarray I
2. Maximum Sum Subarray of Size K
3. Find K Radius Averages
4. Number of Subarrays of Size K with Average ≥ Threshold
5. Defuse the Bomb

**Learn**

* add one
* remove one
* O(n)

---

# Pattern 5: Sliding Window (Variable Size)

Window grows and shrinks.

### Problems

1. Longest Substring Without Repeating Characters
2. Minimum Size Subarray Sum
3. Fruit Into Baskets
4. Longest Repeating Character Replacement
5. Max Consecutive Ones III
6. Longest Subarray of 1's After Deleting One Element
7. Minimum Window Substring

**Learn**

* expand
* shrink
* maintain condition

---

# Pattern 6: Prefix Sum

Instead of recalculating sums.

Store cumulative sums.

### Problems

1. Range Sum Query
2. Find Pivot Index
3. Subarray Sum Equals K
4. Continuous Subarray Sum
5. Find the Highest Altitude
6. Running Sum of 1D Array

**Learn**

* cumulative information
* O(1) range sum

---

# Pattern 7: Difference Array

Efficient range updates.

### Problems

1. Corporate Flight Bookings
2. Car Pooling
3. Range Addition
4. Shifting Letters II

**Learn**

* lazy updates
* interval operations

---

# Pattern 8: HashMap + Array

Need quick lookup.

### Problems

1. Two Sum
2. Contains Duplicate
3. Majority Element
4. Top K Frequent Elements
5. Intersection of Two Arrays
6. Happy Number
7. Find All Numbers Disappeared in an Array

**Learn**

* frequency counting
* lookup
* complements

---

# Pattern 9: Sorting + Arrays

Sort first.

Solve later.

### Problems

1. Merge Intervals
2. Meeting Rooms
3. Largest Number
4. Minimum Difference Between Highest and Lowest
5. Array Partition
6. Sort Colors
7. Relative Sort Array

**Learn**

* greedy after sorting
* custom sorting

---

# Pattern 10: Binary Search on Arrays

Array is sorted.

### Problems

1. Binary Search
2. Search Insert Position
3. First Bad Version
4. Guess Number Higher or Lower
5. Find First and Last Position
6. Search in Rotated Sorted Array
7. Peak Index in Mountain Array

**Learn**

* divide and conquer
* search space

---

# Pattern 11: Greedy on Arrays

Take locally optimal choice.

### Problems

1. Jump Game
2. Jump Game II
3. Gas Station
4. Candy
5. Wiggle Subsequence
6. Can Place Flowers

**Learn**

* local decisions
* proofs

---

# Pattern 12: Simulation

Just simulate the process.

### Problems

1. Rotate Array
2. Spiral Matrix
3. Pascal's Triangle
4. Game of Life
5. Rotate Image
6. Diagonal Traverse

**Learn**

* careful implementation
* boundary handling

---

# Pattern 13: Monotonic Stack (Array-Based)

Maintain increasing or decreasing order.

### Problems

1. Next Greater Element I
2. Daily Temperatures
3. Stock Span
4. Largest Rectangle in Histogram
5. Trapping Rain Water

**Learn**

* nearest greater/smaller
* stack pattern

---

# Pattern 14: Monotonic Queue / Deque

Useful for sliding window maximum/minimum.

### Problems

1. Sliding Window Maximum
2. Shortest Subarray with Sum at Least K
3. Constrained Subsequence Sum

**Learn**

* deque optimization

---

# Pattern 15: Cyclic Sort

Numbers belong to specific positions.

### Problems

1. Missing Number
2. First Missing Positive
3. Find All Missing Numbers
4. Find Duplicate Number
5. Set Mismatch

**Learn**

* index placement
* value-to-index mapping

---

# Suggested learning order

Don't jump around. Follow this sequence:

1. ✅ Basic Traversal
2. ✅ Fast & Slow Pointers
3. ✅ Opposite-End Two Pointers
4. ✅ Sliding Window (Fixed)
5. ✅ Sliding Window (Variable)
6. ✅ Prefix Sum
7. ✅ HashMap
8. ✅ Sorting
9. ✅ Binary Search
10. ✅ Greedy
11. ✅ Simulation
12. ✅ Difference Array
13. ✅ Monotonic Stack
14. ✅ Monotonic Queue
15. ✅ Cyclic Sort

This progression goes from foundational techniques to more advanced patterns.

