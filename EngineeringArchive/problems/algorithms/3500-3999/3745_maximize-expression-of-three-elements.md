---
id: "3745"
slug: "maximize-expression-of-three-elements"
difficulty: "Easy"
category: "Algorithms"
tags: ["greedy","array","enumeration","sorting"]
ac_rate: 79.14061460689105
likes: 1
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximize-expression-of-three-elements/"
leetcode_com_url: "https://leetcode.com/problems/maximize-expression-of-three-elements/"
---

# 3745. 三元素表达式的最大值 / Maximize Expression of Three Elements

## 中文题目

给你一个整数数组 `nums`。

从 `nums` 中选择三个元素 `a`、`b` 和 `c`，它们的下标需 **互不相同** ，使表达式 `a + b - c` 的值最大化。

返回该表达式可能的 **最大值** 。

**示例 1：**

**输入：** nums = \[1,4,2,5\]

**输出：** 8

**解释：**

可以选择 `a = 4`，`b = 5`，`c = 1`。表达式的值为 `4 + 5 - 1 = 8`，这是可能的最大值。

**示例 2：**

**输入：** nums = \[-2,0,5,-2,4\]

**输出：** 11

**解释：**

可以选择 `a = 5`，`b = 4`，`c = -2`。表达式的值为 `5 + 4 - (-2) = 11`，这是可能的最大值。

**提示：**

- `3 <= nums.length <= 100`
- `-100 <= nums[i] <= 100`

## English Statement

You are given an integer array `nums`.

Choose three elements `a`, `b`, and `c` from `nums` at **distinct** indices such that the value of the expression `a + b - c` is maximized.

Return an integer denoting the **maximum possible value** of this expression.

**Example 1:**

**Input:** nums = \[1,4,2,5\]

**Output:** 8

**Explanation:**

We can choose `a = 4`, `b = 5`, and `c = 1`. The expression value is `4 + 5 - 1 = 8`, which is the maximum possible.

**Example 2:**

**Input:** nums = \[-2,0,5,-2,4\]

**Output:** 11

**Explanation:**

We can choose `a = 5`, `b = 4`, and `c = -2`. The expression value is `5 + 4 - (-2) = 11`, which is the maximum possible.

**Constraints:**

- `3 <= nums.length <= 100`
- `-100 <= nums[i] <= 100`

## Hints

- `a` and `b` should be the two largest values in `nums`
- `c` should be the smallest value in `nums`

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maximizeExpressionOfThree(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maximizeExpressionOfThree(vector<int>& nums) {
        
    }
};
```
