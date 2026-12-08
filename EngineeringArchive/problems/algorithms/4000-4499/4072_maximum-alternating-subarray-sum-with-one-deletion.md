---
id: "4072"
slug: "maximum-alternating-subarray-sum-with-one-deletion"
difficulty: "Medium"
category: "Algorithms"
tags: []
ac_rate: 41.52542372881356
likes: 3
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximum-alternating-subarray-sum-with-one-deletion/"
leetcode_com_url: "https://leetcode.com/problems/maximum-alternating-subarray-sum-with-one-deletion/"
---

# 4072. 一次删除后的最大交替子数组和 / Maximum Alternating Subarray Sum With One Deletion

## 中文题目

给你一个整数数组 `nums`。

你最多可以从 `nums` 中删除 **一个** 元素，然后在剩下数组里选一个 **子数组** 。

返回所选子数组的最大可能 **交替和** 。

**子数组** 是数组中连续的 **非空** 元素序列。

数组的 **交替和** 是其偶数下标处元素之和减去奇数下标处元素之和。在计算其交替和之前，所选子数组会**从 0 开始重新编下标**。

**示例 1：**

**输入：** nums = \[5,-5,1\]

**输出：** 11

**解释：**

选择不删除元素，并选择整个数组。其交替和为 `5 - (-5) + 1 = 11`，这是最大可能的值。

**示例 2：**

**输入：** nums = \[10,-5,-100\]

**输出：** 110

**解释：**

删除 `nums[1] = -5` 得到 `[10,-100]`，然后选择整个所得数组。其交替和为 `10 - (-100) = 110`，这是最大可能的值。

**示例 3：**

**输入：** nums = \[4,7\]

**输出：** 7

**解释：**

选择不删除元素，并选择子数组 `[7]`。其交替和为 7，这是最大可能的值。

**提示：**

- `1 <= nums.length <= 105`
- `-105 <= nums[i] <= 105`

## English Statement

You are given an integer array `nums`.

You may delete **at most one** element from `nums`, then choose a **subarray** of the resulting array.

Return the **maximum** possible **alternating sum** of the chosen subarray.

The **alternating sum** of an array is the sum of its elements at even indices minus the sum of its elements at odd indices. The chosen subarray is **reindexed starting from 0** before calculating its alternating sum.

**Example 1:**

**Input:** nums = \[5,-5,1\]

**Output:** 11

**Explanation:**

Choose not to delete an element and select the entire array. Its alternating sum is `5 - (-5) + 1 = 11`, which is the maximum possible.

**Example 2:**

**Input:** nums = \[10,-5,-100\]

**Output:** 110

**Explanation:**

Delete `nums[1] = -5` to obtain `[10,-100]`, then select the entire resulting array. Its alternating sum is `10 - (-100) = 110`, which is the maximum possible.

**Example 3:**

**Input:** nums = \[4,7\]

**Output:** 7

**Explanation:**

Choose not to delete an element and select the subarray `[7]`. Its alternating sum is 7, which is the maximum possible.

**Constraints:**

- `1 <= nums.length <= 105`
- `-105 <= nums[i] <= 105`

## Hints

- **1a (Dynamic Programming)**: Track the maximum alternating sum of a non-empty candidate using two properties: the parity of its retained length and whether a deletion has been used.
- **1b (Dynamic Programming)**: Keeping the current element toggles the parity and adds or subtracts its value accordingly. Deleting it preserves the parity and uses the deletion. You can also start a new candidate with the current element.
- **2a (Prefix and Suffix Dynamic Programming)**: If the deleted element lies inside the chosen subarray, the remaining elements form a left segment followed by a right segment. The right segment begins with a minus sign when the left segment has odd length, and a plus sign otherwise.
- **2b (Prefix and Suffix Dynamic Programming)**: Precompute the best alternating sums of segments ending at each index for each length parity, and of segments starting at each index for each starting sign. Combine these across each possible deletion, and also consider the best subarray without deletion.

## Similar Questions

- [一个子数组循环移动后的最大脉冲值](https://leetcode.cn/problems/maximum-pulse-value-after-one-subarray-rotation/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def maxAlternatingSum(self, nums: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long maxAlternatingSum(vector<int>& nums) {
        
    }
};
```
