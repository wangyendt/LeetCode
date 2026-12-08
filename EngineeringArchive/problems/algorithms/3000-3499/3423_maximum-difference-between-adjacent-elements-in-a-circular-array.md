---
id: "3423"
slug: "maximum-difference-between-adjacent-elements-in-a-circular-array"
difficulty: "Easy"
category: "Algorithms"
tags: ["array"]
ac_rate: 82.51280908888394
likes: 16
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximum-difference-between-adjacent-elements-in-a-circular-array/"
leetcode_com_url: "https://leetcode.com/problems/maximum-difference-between-adjacent-elements-in-a-circular-array/"
---

# 3423. 循环数组中相邻元素的最大差值 / Maximum Difference Between Adjacent Elements in a Circular Array

## 中文题目

给你一个 **循环** 数组 `nums` ，请你找出相邻元素之间的 **最大** 绝对差值。

**注意：**一个循环数组中，第一个元素和最后一个元素是相邻的。

**示例 1：**

**输入：**nums = \[1,2,4\]

**输出：**3

**解释：**

由于 `nums` 是循环的，`nums[0]` 和 `nums[2]` 是相邻的，它们之间的绝对差值是最大值 `|4 - 1| = 3` 。

**示例 2：**

**输入：**nums = \[-5,-10,-5\]

**输出：**5

**解释：**

相邻元素 `nums[0]` 和 `nums[1]` 之间的绝对差值为最大值 `|-5 - (-10)| = 5` 。

**提示：**

- `2 <= nums.length <= 100`
- `-100 <= nums[i] <= 100`

## English Statement

Given a **circular** array `nums`, find the **maximum** absolute difference between adjacent elements.

**Note**: In a circular array, the first and last elements are adjacent.

**Example 1:**

**Input:** nums = \[1,2,4\]

**Output:** 3

**Explanation:**

Because `nums` is circular, `nums[0]` and `nums[2]` are adjacent. They have the maximum absolute difference of `|4 - 1| = 3`.

**Example 2:**

**Input:** nums = \[-5,-10,-5\]

**Output:** 5

**Explanation:**

The adjacent elements `nums[0]` and `nums[1]` have the maximum absolute difference of `|-5 - (-10)| = 5`.

**Constraints:**

- `2 <= nums.length <= 100`
- `-100 <= nums[i] <= 100`

## Hints

- Traverse from the second element to the last element and check the difference of every adjacent pair.
- The edge case is to check the difference between the first and last elements.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maxAdjacentDistance(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maxAdjacentDistance(vector<int>& nums) {
        
    }
};
```
