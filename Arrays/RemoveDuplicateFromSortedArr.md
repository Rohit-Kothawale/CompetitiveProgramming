# Remove Duplicate From Sorted Array

Platform:
LeetCode

Difficulty:
Easy

---

## My Approach

Understand that problem falls under Two Pointer
Because,
Elements need to remove and array should be in-place

Then think about how I can use two pointers to solve this add write a psudo code on paper and then try it out.

---

## Complexity

Time: O(n)

Space: O(1)

---

## Python Code

```python
def removeDuplicates(self, nums: List[int]) -> int:
        seen = nums[0]
        r = 0
        w = 0
        n = len(nums)

        while r < n:
            if nums[r] != seen:
                w = w + 1
                nums[w] = nums[r]
                seen = nums[r]
            
            r = r + 1
        
        return w + 1
```

---

## Mistakes

- NA

---

## Pattern

- Two pointer

---

What is the core idea?
- Collect all unique elements to the front.

Which pattern does it use?
- Two pointer

