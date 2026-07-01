# Remove Element

Platform:
LeetCode

Difficulty:
Easy

---

## My Approach

Swap elements to put element matching value to the last.

Count the number of elements which are matching to the given value present in the array

return total element in the array - count

---

## Complexity

Time: O(n)

Space: O(1)

---

## Python Code

```python
def removeElement(self, nums: List[int], val: int) -> int:
        count = 0
        i = 0
        n = len(nums)
        j = n - 1
        if n == 1:
            if nums[i] == val:
                return 0

        while i <= j:
            if j == i+1:
                if nums[j] == val:
                    count = count + 1
                    j = j - 1

            if nums[i] == val:
                if nums[i] == nums[j]:
                    j = j - 1
                    count = count + 1
                    continue
                
                temp = nums[i]
                nums[i] = nums[j]
                nums[j] = temp

                j = j - 1
                count = count + 1

            i = i + 1
        
        return n-count
        
```

---

## Mistakes

- Not able to recognise pattern, that is I want to remove or compress the elements, so I need one read and one write pointer, so it should falls under the two pointer pattern.

---

## Optimized Python Code

```python
def removeElement(self, nums: List[int], val: int) -> int:
        n = len(nums)
        r = 0
        w = 0

        while r < n:
            if nums[r] != val:
                nums[w] = nums[r]
                w = w + 1
            
            r = r + 1
        
        return w
        
```

---

## Pattern

- Two pointer

---

What is the core idea?
- Collect all valid elements to the front.

Which pattern does it use?
- Two pointer
