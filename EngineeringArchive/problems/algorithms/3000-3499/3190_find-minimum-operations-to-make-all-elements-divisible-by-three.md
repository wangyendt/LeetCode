---
id: "3190"
slug: "find-minimum-operations-to-make-all-elements-divisible-by-three"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","math"]
ac_rate: 87.58148392294734
likes: 20
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-minimum-operations-to-make-all-elements-divisible-by-three/"
leetcode_com_url: "https://leetcode.com/problems/find-minimum-operations-to-make-all-elements-divisible-by-three/"
---

# 3190. 使所有元素都可以被 3 整除的最少操作数 / Find Minimum Operations to Make All Elements Divisible by Three

## 中文题目

给你一个整数数组 `nums` 。一次操作中，你可以将 `nums` 中的 **任意** 一个元素增加或者减少 1 。

请你返回将 `nums` 中所有元素都可以被 3 整除的 **最少** 操作次数。

**示例 1：**

**输入：**nums = \[1,2,3,4\]

**输出：**3

**解释：**

通过以下 3 个操作，数组中的所有元素都可以被 3 整除：

- 将 1 减少 1 。
- 将 2 增加 1 。
- 将 4 减少 1 。

**示例 2：**

**输入：**nums = \[3,6,9\]

**输出：**0

**提示：**

- `1 <= nums.length <= 50`
- `1 <= nums[i] <= 50`

## English Statement

You are given an integer array `nums`. In one operation, you can add or subtract 1 from **any** element of `nums`.

Return the **minimum** number of operations to make all elements of `nums` divisible by 3.

**Example 1:**

**Input:** nums = \[1,2,3,4\]

**Output:** 3

**Explanation:**

All array elements can be made divisible by 3 using 3 operations:

- Subtract 1 from 1.
- Add 1 to 2.
- Subtract 1 from 4.

**Example 2:**

**Input:** nums = \[3,6,9\]

**Output:** 0

**Constraints:**

- `1 <= nums.length <= 50`
- `1 <= nums[i] <= 50`

## Hints

- If `x % 3 != 0` we can always increment or decrement `x` such that we only need 1 operation.
- Add `min(nums[i] % 3, 3 - (nums[i] % 3))` to the count of operations.

## Similar Questions

- [最小操作次数使数组元素相等](https://leetcode.cn/problems/minimum-moves-to-equal-array-elements/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def minimumOperations(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minimumOperations(vector<int>& nums) {
        
    }
};
```
