---
id: "3852"
slug: "smallest-pair-with-different-frequencies"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","hash-table","counting"]
ac_rate: 76.68430335097001
likes: 4
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/smallest-pair-with-different-frequencies/"
leetcode_com_url: "https://leetcode.com/problems/smallest-pair-with-different-frequencies/"
---

# 3852. 不同频率的最小数对 / Smallest Pair With Different Frequencies

## 中文题目

给你一个整数数组 `nums`。

从 `nums` 中找出两个 **互不相同** 的值 `x` 和 `y`，使得：

- `x < y`
- `x` 和 `y` 在 `nums` 中的频率不同。

在所有满足条件的数对中：

- 选择 `x` 的值尽可能小的数对。
- 如果存在多个 `x` 相同的数对，选择 `y` 的值尽可能小的那个。

返回一个整数数组 `[x, y]`。如果不存在有效的数对，返回 `[-1, -1]`。

一个值 `x` 的 **频率** 是指它在数组中出现的次数。

**示例 1：**

**输入：** nums = \[1,1,2,2,3,4\]

**输出：** \[1,3\]

**解释：**

最小的值是 1，频率为 2。比 1 大且频率与 1 不同的最小值是 3，其频率为 1。因此，答案是 `[1, 3]`。

**示例 2：**

**输入：** nums = \[1,5\]

**输出：** \[-1,-1\]

**解释：**

两个值的频率相同，因此不存在有效的数对。返回 `[-1, -1]`。

**示例 3：**

**输入：** nums = \[7\]

**输出：** \[-1,-1\]

**解释：**

数组中只有一个值，因此不存在有效的数对。返回 `[-1, -1]`。

**提示：**

- `1 <= nums.length <= 100`
- `1 <= nums[i] <= 100`

## English Statement

You are given an integer array `nums`.

Consider all pairs of **distinct** values `x` and `y` from `nums` such that:

- `x < y`
- `x` and `y` have different frequencies in `nums`.

Among all such pairs:

- Choose the pair with the smallest possible value of `x`.
- If multiple pairs have the same `x`, choose the one with the smallest possible value of `y`.

Return an integer array `[x, y]`. If no valid pair exists, return `[-1, -1]`.

**Example 1:**

**Input:** nums = \[1,1,2,2,3,4\]

**Output:** \[1,3\]

**Explanation:**

The smallest value is 1 with a frequency of 2, and the smallest value greater than 1 that has a different frequency from 1 is 3 with a frequency of 1. Thus, the answer is `[1, 3]`.

**Example 2:**

**Input:** nums = \[1,5\]

**Output:** \[-1,-1\]

**Explanation:**

Both values have the same frequency, so no valid pair exists. Return `[-1, -1]`.

**Example 3:**

**Input:** nums = \[7\]

**Output:** \[-1,-1\]

**Explanation:**

There is only one value in the array, so no valid pair exists. Return `[-1, -1]`.

**Constraints:**

- `1 <= nums.length <= 100`
- `1 <= nums[i] <= 100`

## Hints

- Calculate the frequency of each element in the array using a hash map or frequency array.
- Find the smallest element that has a different frequency from the smallest element.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minDistinctFreqPair(self, nums: list[int]) -> list[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> minDistinctFreqPair(vector<int>& nums) {
        
    }
};
```
