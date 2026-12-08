---
id: "3444"
slug: "minimum-increments-for-target-multiples-in-an-array"
difficulty: "Hard"
category: "Algorithms"
tags: ["bit-manipulation","array","math","dynamic-programming","bitmask","number-theory"]
ac_rate: 46.12452350698857
likes: 8
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-increments-for-target-multiples-in-an-array/"
leetcode_com_url: "https://leetcode.com/problems/minimum-increments-for-target-multiples-in-an-array/"
---

# 3444. 使数组包含目标值倍数的最少增量 / Minimum Increments for Target Multiples in an Array

## 中文题目

给你两个数组 `nums` 和 `target` 。

在一次操作中，你可以将 `nums` 中的任意一个元素递增 1 。

返回要使 `target` 中的每个元素在 `nums` 中 **至少** 存在一个倍数所需的 **最少操作次数** 。

**示例 1：**

**输入：**nums = \[1,2,3\], target = \[4\]

**输出：**1

**解释：**

满足题目条件的最少操作次数是 1 。

- 将 3 增加到 4 ，需要 1 次操作，4 是目标值 4 的倍数。

**示例 2：**

**输入：**nums = \[8,4\], target = \[10,5\]

**输出：**2

**解释：**

满足题目条件的最少操作次数是 2 。

- 将 8 增加到 10 ，需要 2 次操作，10 是目标值 5 和 10 的倍数。

**示例 3：**

**输入：**nums = \[7,9,10\], target = \[7\]

**输出：**0

**解释：**

数组中已经包含目标值 7 的一个倍数，不需要执行任何额外操作。

**提示：**

- `1 <= nums.length <= 5 * 104`
- `1 <= target.length <= 4`
- `target.length <= nums.length`
- `1 <= nums[i], target[i] <= 104`

## English Statement

You are given two arrays, `nums` and `target`.

In a single operation, you may increment any element of `nums` by 1.

Return **the minimum number** of operations required so that each element in `target` has **at least** one multiple in `nums`.

**Example 1:**

**Input:** nums = \[1,2,3\], target = \[4\]

**Output:** 1

**Explanation:**

The minimum number of operations required to satisfy the condition is 1.

- Increment 3 to 4 with just one operation, making 4 a multiple of itself.

**Example 2:**

**Input:** nums = \[8,4\], target = \[10,5\]

**Output:** 2

**Explanation:**

The minimum number of operations required to satisfy the condition is 2.

- Increment 8 to 10 with 2 operations, making 10 a multiple of both 5 and 10.

**Example 3:**

**Input:** nums = \[7,9,10\], target = \[7\]

**Output:** 0

**Explanation:**

Target 7 already has a multiple in nums, so no additional operations are needed.

**Constraints:**

- `1 <= nums.length <= 5 * 104`
- `1 <= target.length <= 4`
- `target.length <= nums.length`
- `1 <= nums[i], target[i] <= 104`

## Hints

- Use bitmask dynamic programming.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minimumIncrements(self, nums: List[int], target: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minimumIncrements(vector<int>& nums, vector<int>& target) {
        
    }
};
```
