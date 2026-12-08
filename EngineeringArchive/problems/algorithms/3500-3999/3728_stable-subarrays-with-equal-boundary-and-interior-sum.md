---
id: "3728"
slug: "stable-subarrays-with-equal-boundary-and-interior-sum"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","hash-table","prefix-sum"]
ac_rate: 35.45079801289504
likes: 25
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/stable-subarrays-with-equal-boundary-and-interior-sum/"
leetcode_com_url: "https://leetcode.com/problems/stable-subarrays-with-equal-boundary-and-interior-sum/"
---

# 3728. 边界与内部和相等的稳定子数组 / Stable Subarrays With Equal Boundary and Interior Sum

## 中文题目

给你一个整数数组 `capacity`。

当满足以下条件时，子数组 `capacity[l..r]` 被视为 **稳定** 数组：

- 其长度 **至少** 为 3。
- **首** 元素与 **尾** 元素都等于它们之间所有元素的 **和**（即 `capacity[l] = capacity[r] = capacity[l + 1] + capacity[l + 2] + ... + capacity[r - 1]`）。

返回一个整数，表示 **稳定子数组** 的数量。

**子数组** 是数组中的连续且非空的元素序列。

**示例 1：**

**输入：** capacity = \[9,3,3,3,9\]

**输出：** 2

**解释：**

- `[9,3,3,3,9]` 是稳定数组，因为首尾元素都是 9，且它们之间元素之和为 `3 + 3 + 3 = 9`。
- `[3,3,3]` 是稳定数组，因为首尾元素都是 3，且它们之间元素之和为 3。

**示例 2：**

**输入：** capacity = \[1,2,3,4,5\]

**输出：** 0

**解释：**

不存在长度至少为 3 且首尾元素相等的子数组，因此答案为 0。

**示例 3：**

**输入：** capacity = \[-4,4,0,0,-8,-4\]

**输出：** 1

**解释：**

`[-4,4,0,0,-8,-4]` 是稳定数组，因为首尾元素都是 -4，且它们之间元素之和为 `4 + 0 + 0 + (-8) = -4`。

**提示：**

- `3 <= capacity.length <= 105`
- `-109 <= capacity[i] <= 109`

## English Statement

You are given an integer array `capacity`.

A subarray `capacity[l..r]` is considered **stable** if:

- Its length is **at least** 3.
- The **first** and **last** elements are each equal to the **sum** of all elements **strictly between** them (i.e., `capacity[l] = capacity[r] = capacity[l + 1] + capacity[l + 2] + ... + capacity[r - 1]`).

Return an integer denoting the number of **stable subarrays**.

**Example 1:**

**Input:** capacity = \[9,3,3,3,9\]

**Output:** 2

**Explanation:**

- `[9,3,3,3,9]` is stable because the first and last elements are both 9, and the sum of the elements strictly between them is `3 + 3 + 3 = 9`.
- `[3,3,3]` is stable because the first and last elements are both 3, and the sum of the elements strictly between them is 3.

**Example 2:**

**Input:** capacity = \[1,2,3,4,5\]

**Output:** 0

**Explanation:**

No subarray of length at least 3 has equal first and last elements, so the answer is 0.

**Example 3:**

**Input:** capacity = \[-4,4,0,0,-8,-4\]

**Output:** 1

**Explanation:**

`[-4,4,0,0,-8,-4]` is stable because the first and last elements are both -4, and the sum of the elements strictly between them is `4 + 0 + 0 + (-8) = -4`

**Constraints:**

- `3 <= capacity.length <= 105`
- `-109 <= capacity[i] <= 109`

## Hints

- Use prefix sums
- Let the prefix sum array be `p`; notice that for a stable range `[l, r]`, the condition becomes `p[r - 1] - p[l] == a[r]` and `a[l] == a[r]`
- For each index `r`, you want to count the number of previous indices `l` such that `p[l] == p[r - 1] - a[r]` and `a[l] == a[r]`
- You can do this efficiently by maintaining a map from `(a[i], p[i])` to a frequency count as you iterate

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def countStableSubarrays(self, capacity: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long countStableSubarrays(vector<int>& capacity) {
        
    }
};
```
