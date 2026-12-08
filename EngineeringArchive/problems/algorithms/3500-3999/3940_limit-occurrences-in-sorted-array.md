---
id: "3940"
slug: "limit-occurrences-in-sorted-array"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","two-pointers"]
ac_rate: 73.85637618195757
likes: 1
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/limit-occurrences-in-sorted-array/"
leetcode_com_url: "https://leetcode.com/problems/limit-occurrences-in-sorted-array/"
---

# 3940. 限制有序数组中的元素出现次数 / Limit Occurrences in Sorted Array

## 中文题目

给你一个 **按升序排序** 的整数数组 `nums` 和一个整数 `k`。

返回一个数组，使得每个 **不同** 元素最多出现 `k` 次，同时保持 `nums` 中元素的相对顺序不变。

**示例 1：**

**输入：** nums = \[1,1,1,2,2,3\], k = 2

**输出：** \[1,1,2,2,3\]

**解释：**

每个元素最多可以出现 2 次。

- 元素 1 出现了 3 次，因此只保留其中 2 次。
- 元素 2 出现了 2 次，因此全部保留。
- 元素 3 出现了 1 次，因此保留。

因此，结果数组为 `[1, 1, 2, 2, 3]`。

**示例 2：**

**输入：** nums = \[1,2,3\], k = 1

**输出：** \[1,2,3\]

**解释：**

所有元素都互不相同，且已经最多只出现一次，因此数组保持不变。

**提示：**

- `1 <= nums.length <= 100`
- `1 <= nums[i] <= 100`
- `nums` 按非递减顺序排序。
- `1 <= k <= nums.length`

**进阶：**

- 你能使用原地算法，并仅使用 `O(1)` 额外空间解决该问题吗？
- 注意：用于返回结果或调整结果大小所占用的空间不计入上述空间复杂度，因为有些语言不支持原地调整数组大小。

## English Statement

You are given a **sorted** integer array `nums` and an integer `k`.

Return an array such that each **distinct** element appears **at most** `k` times, while preserving the relative order of the elements in `nums`.

Note: If a distinct element appears **at least** `k` times, then it must appear **exactly** `k` times in the resulting array.

**Example 1:**

**Input:** nums = \[1,1,1,2,2,3\], k = 2

**Output:** \[1,1,2,2,3\]

**Explanation:**

Each element can appear at most 2 times.

- The element 1 appears 3 times, so only 2 occurrences are kept.
- The element 2 appears 2 times, so both occurrences are kept.
- The element 3 appears 1 time, so it is kept.

Thus, the resulting array is `[1, 1, 2, 2, 3]`.

**Example 2:**

**Input:** nums = \[1,2,3\], k = 1

**Output:** \[1,2,3\]

**Explanation:**

All elements are distinct and already appear at most once, so the array remains unchanged.

**Constraints:**

- `1 <= nums.length <= 100`
- `1 <= nums[i] <= 100`
- `nums` is sorted in non-decreasing order.
- `1 <= k <= nums.length`

**Follow-up:**

- Can you solve this in-place using O(1) extra space?
- Note that the space used for returning or resizing the result does not count toward the space complexity mentioned above, as some languages do not support in-place resizing.

## Hints

- Go through the array, maintaining a counter of the number of occurrences of the largest integer so far.
- If the counter is currently more than `k`, ignore the current element.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def limitOccurrences(self, nums: list[int], k: int) -> list[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> limitOccurrences(vector<int>& nums, int k) {
        
    }
};
```
