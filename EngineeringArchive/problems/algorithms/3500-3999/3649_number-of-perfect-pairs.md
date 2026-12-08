---
id: "3649"
slug: "number-of-perfect-pairs"
difficulty: "Medium"
category: "Algorithms"
tags: []
ac_rate: 52.519788918205805
likes: 16
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/number-of-perfect-pairs/"
leetcode_com_url: "https://leetcode.com/problems/number-of-perfect-pairs/"
---

# 3649. 完美对的数目 / Number of Perfect Pairs

## 中文题目

给你一个整数数组 `nums`。

如果一对下标 `(i, j)` 满足以下条件，则称其为 **完美** 的：

- `i < j`
- 令 `a = nums[i]`，`b = nums[j]`。那么：

  - `min(|a - b|, |a + b|) <= min(|a|, |b|)`
  - `max(|a - b|, |a + b|) >= max(|a|, |b|)`

返回 **不同** 完美对 的数量。

**注意：**绝对值 `|x|` 指的是 `x` 的 **非负** 值。

**示例 1:**

**输入:** nums = \[0,1,2,3\]

**输出:** 2

**解释:**

有 2 个完美对：

| `(i, j)` | `(a, b)` | `min(\|a − b\|, \|a + b\|)` | `min(\|a\|, \|b\|)` | `max(\|a − b\|, \|a + b\|)` | `max(\|a\|, \|b\|)` |
| --- | --- | --- | --- | --- | --- |
| (1, 2) | (1, 2) | `min(\|1 − 2\|, \|1 + 2\|) = 1` | 1 | `max(\|1 − 2\|, \|1 + 2\|) = 3` | 2 |
| (2, 3) | (2, 3) | `min(\|2 − 3\|, \|2 + 3\|) = 1` | 2 | `max(\|2 − 3\|, \|2 + 3\|) = 5` | 3 |

**示例 2:**

**输入:** nums = \[-3,2,-1,4\]

**输出:** 4

**解释:**

有 4 个完美对：

| `(i, j)` | `(a, b)` | `min(\|a − b\|, \|a + b\|)` | `min(\|a\|, \|b\|)` | `max(\|a − b\|, \|a + b\|)` | `max(\|a\|, \|b\|)` |
| --- | --- | --- | --- | --- | --- |
| (0, 1) | (-3, 2) | `min(\|-3 - 2\|, \|-3 + 2\|) = 1` | 2 | `max(\|-3 - 2\|, \|-3 + 2\|) = 5` | 3 |
| (0, 3) | (-3, 4) | `min(\|-3 - 4\|, \|-3 + 4\|) = 1` | 3 | `max(\|-3 - 4\|, \|-3 + 4\|) = 7` | 4 |
| (1, 2) | (2, -1) | `min(\|2 - (-1)\|, \|2 + (-1)\|) = 1` | 1 | `max(\|2 - (-1)\|, \|2 + (-1)\|) = 3` | 2 |
| (1, 3) | (2, 4) | `min(\|2 - 4\|, \|2 + 4\|) = 2` | 2 | `max(\|2 - 4\|, \|2 + 4\|) = 6` | 4 |

**示例 3:**

**输入:** nums = \[1,10,100,1000\]

**输出:** 0

**解释:**

没有完美对。因此，答案是 0。

**提示:**

- `2 <= nums.length <= 105`
- `-109 <= nums[i] <= 109`

## English Statement

You are given an integer array `nums`.

A pair of indices `(i, j)` is called **perfect** if the following conditions are satisfied:

- `i < j`
- Let `a = nums[i]`, `b = nums[j]`. Then:

  - `min(|a - b|, |a + b|) <= min(|a|, |b|)`
  - `max(|a - b|, |a + b|) >= max(|a|, |b|)`

Return the number of **distinct** perfect pairs.

**Note:** The absolute value `|x|` refers to the **non-negative** value of `x`.

**Example 1:**

**Input:** nums = \[0,1,2,3\]

**Output:** 2

**Explanation:**

There are 2 perfect pairs:

| `(i, j)` | `(a, b)` | `min(\|a − b\|, \|a + b\|)` | `min(\|a\|, \|b\|)` | `max(\|a − b\|, \|a + b\|)` | `max(\|a\|, \|b\|)` |
| --- | --- | --- | --- | --- | --- |
| (1, 2) | (1, 2) | `min(\|1 − 2\|, \|1 + 2\|) = 1` | 1 | `max(\|1 − 2\|, \|1 + 2\|) = 3` | 2 |
| (2, 3) | (2, 3) | `min(\|2 − 3\|, \|2 + 3\|) = 1` | 2 | `max(\|2 − 3\|, \|2 + 3\|) = 5` | 3 |

**Example 2:**

**Input:** nums = \[-3,2,-1,4\]

**Output:** 4

**Explanation:**

There are 4 perfect pairs:

| `(i, j)` | `(a, b)` | `min(\|a − b\|, \|a + b\|)` | `min(\|a\|, \|b\|)` | `max(\|a − b\|, \|a + b\|)` | `max(\|a\|, \|b\|)` |
| --- | --- | --- | --- | --- | --- |
| (0, 1) | (-3, 2) | `min(\|-3 - 2\|, \|-3 + 2\|) = 1` | 2 | `max(\|-3 - 2\|, \|-3 + 2\|) = 5` | 3 |
| (0, 3) | (-3, 4) | `min(\|-3 - 4\|, \|-3 + 4\|) = 1` | 3 | `max(\|-3 - 4\|, \|-3 + 4\|) = 7` | 4 |
| (1, 2) | (2, -1) | `min(\|2 - (-1)\|, \|2 + (-1)\|) = 1` | 1 | `max(\|2 - (-1)\|, \|2 + (-1)\|) = 3` | 2 |
| (1, 3) | (2, 4) | `min(\|2 - 4\|, \|2 + 4\|) = 2` | 2 | `max(\|2 - 4\|, \|2 + 4\|) = 6` | 4 |

**Example 3:**

**Input:** nums = \[1,10,100,1000\]

**Output:** 0

**Explanation:**

There are no perfect pairs. Thus, the answer is 0.

**Constraints:**

- `2 <= nums.length <= 105`
- `-109 <= nums[i] <= 109`

## Hints

- For any pair (a, b), let `x = |a|` and `y = |b|` and assume `x <= y`; the two conditions simplify to `y <= 2*x`.
- Sort the array by absolute value.
- Maintain two pointers `i` and `j` (starting at 0 and 1): for each `i`, advance `j` while `abs(nums[j]) <= 2*abs(nums[i])`.
- For each `i`, add `j - i - 1` to your answer.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def perfectPairs(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long perfectPairs(vector<int>& nums) {
        
    }
};
```
