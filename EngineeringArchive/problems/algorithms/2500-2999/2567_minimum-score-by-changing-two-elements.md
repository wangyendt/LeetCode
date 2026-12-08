---
id: "2567"
slug: "minimum-score-by-changing-two-elements"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","array","sorting"]
ac_rate: 62.22963152945199
likes: 51
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/minimum-score-by-changing-two-elements/"
leetcode_com_url: "https://leetcode.com/problems/minimum-score-by-changing-two-elements/"
---

# 2567. 修改两个元素的最小分数 / Minimum Score by Changing Two Elements

## 中文题目

给定一个整数数组 `nums`。

- `nums` 的 **低分** 是指 `nums` 中两个不同下标对应的元素之间的 **最小** 绝对差。
- `nums` 的 **高分** 是指 `nums` 中两个不同下标对应的元素之间的 **最大** 绝对差。
- `nums` 的 **分数** 是其 **高分** 与 **低分** 之和。

返回 **修改** `nums` 中 **两个元素** 后能够得到的 **最小分数**。

**示例 1：**

**输入：** nums = \[1,4,7,8,5\]

**输出：** 3

**解释：**

- 将 `nums[0]` 和 `nums[1]` 都修改为 6，使 `nums` 变为 \[6,6,7,8,5\]。
- 低分为最小绝对差：|6 - 6| = 0。
- 高分为最大绝对差：|8 - 5| = 3。
- 高分与低分之和为 3。

**示例 2：**

**输入：** nums = \[1,4,3\]

**输出：** 0

**解释：**

- 将 `nums[1]` 和 `nums[2]` 都修改为 1，使 `nums` 变为 \[1,1,1\]。
- 最大绝对差与最小绝对差之和为 0。

**提示：**

- `3 <= nums.length <= 105`
- `1 <= nums[i] <= 109`

## English Statement

You are given an integer array `nums`.

- The **low** score of `nums` is the **minimum** absolute difference between elements at two different indices in `nums`.
- The **high** score of `nums` is the **maximum** absolute difference between elements at two different indices in `nums`.
- The **score** of `nums` is the sum of the **high** and **low** scores.

Return the **minimum score** after **changing two elements** of `nums`.

**Example 1:**

**Input:** nums = \[1,4,7,8,5\]

**Output:** 3

**Explanation:**

- Change `nums[0]` and `nums[1]` to be 6 so that `nums` becomes \[6,6,7,8,5\].
- The low score is the minimum absolute difference: |6 - 6| = 0.
- The high score is the maximum absolute difference: |8 - 5| = 3.
- The sum of high and low score is 3.

**Example 2:**

**Input:** nums = \[1,4,3\]

**Output:** 0

**Explanation:**

- Change `nums[1]` and `nums[2]` to 1 so that `nums` becomes \[1,1,1\].
- The sum of maximum absolute difference and minimum absolute difference is 0.

**Constraints:**

- `3 <= nums.length <= 105`
- `1 <= nums[i] <= 109`

## Hints

- Changing the minimum or maximum values will only minimize the score.
- Think about what all possible pairs of minimum and maximum values can be changed to form the minimum score.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minimizeSum(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minimizeSum(vector<int>& nums) {
        
    }
};
```
