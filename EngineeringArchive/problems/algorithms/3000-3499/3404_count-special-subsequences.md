---
id: "3404"
slug: "count-special-subsequences"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","hash-table","math","enumeration"]
ac_rate: 42.967713401149936
likes: 22
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-special-subsequences/"
leetcode_com_url: "https://leetcode.com/problems/count-special-subsequences/"
---

# 3404. 统计特殊子序列的数目 / Count Special Subsequences

## 中文题目

给你一个只包含正整数的数组 `nums` 。

**特殊子序列** 是一个长度为 4 的子序列，用下标 `(p, q, r, s)` 表示，它们满足 `p < q < r < s` ，且这个子序列 **必须** 满足以下条件：

- `nums[p] * nums[r] == nums[q] * nums[s]`
- 相邻坐标之间至少间隔 **一个** 数字。换句话说，`q - p > 1` ，`r - q > 1` 且 `s - r > 1` 。

子序列指的是从原数组中删除零个或者更多元素后，剩下元素不改变顺序组成的数字序列。

请你返回 `nums` 中不同 **特殊子序列** 的数目。

**示例 1：**

**输入：**nums = \[1,2,3,4,3,6,1\]

**输出：**1

**解释：**

`nums` 中只有一个特殊子序列。

- `(p, q, r, s) = (0, 2, 4, 6)` ：

  - 对应的元素为 `(1, 3, 3, 1)` 。
  - `nums[p] * nums[r] = nums[0] * nums[4] = 1 * 3 = 3`
  - `nums[q] * nums[s] = nums[2] * nums[6] = 3 * 1 = 3`

**示例 2：**

**输入：**nums = \[3,4,3,4,3,4,3,4\]

**输出：**3

**解释：**

`nums` 中共有三个特殊子序列。

- `(p, q, r, s) = (0, 2, 4, 6)` ：

  - 对应元素为 `(3, 3, 3, 3)` 。
  - `nums[p] * nums[r] = nums[0] * nums[4] = 3 * 3 = 9`
  - `nums[q] * nums[s] = nums[2] * nums[6] = 3 * 3 = 9`
- `(p, q, r, s) = (1, 3, 5, 7)` ：

  - 对应元素为 `(4, 4, 4, 4)` 。
  - `nums[p] * nums[r] = nums[1] * nums[5] = 4 * 4 = 16`
  - `nums[q] * nums[s] = nums[3] * nums[7] = 4 * 4 = 16`
- `(p, q, r, s) = (0, 2, 5, 7)` ：

  - 对应元素为 `(3, 3, 4, 4)` 。
  - `nums[p] * nums[r] = nums[0] * nums[5] = 3 * 4 = 12`
  - `nums[q] * nums[s] = nums[2] * nums[7] = 3 * 4 = 12`

**提示：**

- `7 <= nums.length <= 1000`
- `1 <= nums[i] <= 1000`

## English Statement

You are given an array `nums` consisting of positive integers.

A **special subsequence** is defined as a subsequence of length 4, represented by indices `(p, q, r, s)`, where `p < q < r < s`. This subsequence **must** satisfy the following conditions:

- `nums[p] * nums[r] == nums[q] * nums[s]`
- There must be *at least* **one** element between each pair of indices. In other words, `q - p > 1`, `r - q > 1` and `s - r > 1`.

Return the *number* of different **special** **subsequences** in `nums`.

**Example 1:**

**Input:** nums = \[1,2,3,4,3,6,1\]

**Output:** 1

**Explanation:**

There is one special subsequence in `nums`.

- `(p, q, r, s) = (0, 2, 4, 6)`:

  - This corresponds to elements `(1, 3, 3, 1)`.
  - `nums[p] * nums[r] = nums[0] * nums[4] = 1 * 3 = 3`
  - `nums[q] * nums[s] = nums[2] * nums[6] = 3 * 1 = 3`

**Example 2:**

**Input:** nums = \[3,4,3,4,3,4,3,4\]

**Output:** 3

**Explanation:**

There are three special subsequences in `nums`.

- `(p, q, r, s) = (0, 2, 4, 6)`:

  - This corresponds to elements `(3, 3, 3, 3)`.
  - `nums[p] * nums[r] = nums[0] * nums[4] = 3 * 3 = 9`
  - `nums[q] * nums[s] = nums[2] * nums[6] = 3 * 3 = 9`
- `(p, q, r, s) = (1, 3, 5, 7)`:

  - This corresponds to elements `(4, 4, 4, 4)`.
  - `nums[p] * nums[r] = nums[1] * nums[5] = 4 * 4 = 16`
  - `nums[q] * nums[s] = nums[3] * nums[7] = 4 * 4 = 16`
- `(p, q, r, s) = (0, 2, 5, 7)`:

  - This corresponds to elements `(3, 3, 4, 4)`.
  - `nums[p] * nums[r] = nums[0] * nums[5] = 3 * 4 = 12`
  - `nums[q] * nums[s] = nums[2] * nums[7] = 3 * 4 = 12`

**Constraints:**

- `7 <= nums.length <= 1000`
- `1 <= nums[i] <= 1000`

## Hints

- Count pairs where `nums[p] / nums[q]` equals `nums[s] / nums[r]`, using GCD to handle ratios efficiently.
- Try iterating over `(p, q)` pairs and efficiently count valid `(r, s)` pairs with the same ratio.

## Similar Questions

- [直线上最多的点数](https://leetcode.cn/problems/max-points-on-a-line/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def numberOfSubsequences(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long numberOfSubsequences(vector<int>& nums) {
        
    }
};
```
