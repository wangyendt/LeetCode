---
id: "1887"
slug: "reduction-operations-to-make-the-array-elements-equal"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","sorting"]
ac_rate: 70.22734491990742
likes: 49
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/reduction-operations-to-make-the-array-elements-equal/"
leetcode_com_url: "https://leetcode.com/problems/reduction-operations-to-make-the-array-elements-equal/"
---

# 1887. 使数组元素相等的减少操作次数 / Reduction Operations to Make the Array Elements Equal

## 中文题目

给你一个整数数组 `nums` ，你的目标是令 `nums` 中的所有元素相等。完成一次减少操作需要遵照下面的几个步骤：

1. 找出 `nums` 中的 **最大** 值。记这个值为 `largest` 并取其下标 `i` （**下标从 0 开始计数**）。如果有多个元素都是最大值，则取最小的 `i` 。
2. 找出 `nums` 中的 **下一个最大** 值，这个值 **严格小于** `largest` ，记为 `nextLargest` 。
3. 将 `nums[i]` 减少到 `nextLargest` 。

返回使 `nums` 中的所有元素相等的操作次数。

**示例 1：**

```
输入：nums = [5,1,3]
输出：3
解释：需要 3 次操作使 nums 中的所有元素相等：
1. largest = 5 下标为 0 。nextLargest = 3 。将 nums[0] 减少到 3 。nums = [3,1,3] 。
2. largest = 3 下标为 0 。nextLargest = 1 。将 nums[0] 减少到 1 。nums = [1,1,3] 。
3. largest = 3 下标为 2 。nextLargest = 1 。将 nums[2] 减少到 1 。nums = [1,1,1] 。
```

**示例 2：**

```
输入：nums = [1,1,1]
输出：0
解释：nums 中的所有元素已经是相等的。
```

**示例 3：**

```
输入：nums = [1,1,2,2,3]
输出：4
解释：需要 4 次操作使 nums 中的所有元素相等：
1. largest = 3 下标为 4 。nextLargest = 2 。将 nums[4] 减少到 2 。nums = [1,1,2,2,2] 。
2. largest = 2 下标为 2 。nextLargest = 1 。将 nums[2] 减少到 1 。nums = [1,1,1,2,2] 。 
3. largest = 2 下标为 3 。nextLargest = 1 。将 nums[3] 减少到 1 。nums = [1,1,1,1,2] 。 
4. largest = 2 下标为 4 。nextLargest = 1 。将 nums[4] 减少到 1 。nums = [1,1,1,1,1] 。
```

**提示：**

- `1 <= nums.length <= 5 * 104`
- `1 <= nums[i] <= 5 * 104`

## English Statement

Given an integer array `nums`, your goal is to make all elements in `nums` equal. To complete one operation, follow these steps:

1. Find the **largest** value in `nums`. Let its index be `i` (**0-indexed**) and its value be `largest`. If there are multiple elements with the largest value, pick the smallest `i`.
2. Find the **next largest** value in `nums` **strictly smaller** than `largest`. Let its value be `nextLargest`.
3. Reduce `nums[i]` to `nextLargest`.

Return *the number of operations to make all elements in* `nums` *equal*.

**Example 1:**

```
Input: nums = [5,1,3]
Output: 3
Explanation: It takes 3 operations to make all elements in nums equal:
1. largest = 5 at index 0. nextLargest = 3. Reduce nums[0] to 3. nums = [3,1,3].
2. largest = 3 at index 0. nextLargest = 1. Reduce nums[0] to 1. nums = [1,1,3].
3. largest = 3 at index 2. nextLargest = 1. Reduce nums[2] to 1. nums = [1,1,1].
```

**Example 2:**

```
Input: nums = [1,1,1]
Output: 0
Explanation: All elements in nums are already equal.
```

**Example 3:**

```
Input: nums = [1,1,2,2,3]
Output: 4
Explanation: It takes 4 operations to make all elements in nums equal:
1. largest = 3 at index 4. nextLargest = 2. Reduce nums[4] to 2. nums = [1,1,2,2,2].
2. largest = 2 at index 2. nextLargest = 1. Reduce nums[2] to 1. nums = [1,1,1,2,2].
3. largest = 2 at index 3. nextLargest = 1. Reduce nums[3] to 1. nums = [1,1,1,1,2].
4. largest = 2 at index 4. nextLargest = 1. Reduce nums[4] to 1. nums = [1,1,1,1,1].
```

**Constraints:**

- `1 <= nums.length <= 5 * 104`
- `1 <= nums[i] <= 5 * 104`

## Hints

- Sort the array.
- Try to reduce all elements with maximum value to the next maximum value in one operation.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def reductionOperations(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int reductionOperations(vector<int>& nums) {
        
    }
};
```
