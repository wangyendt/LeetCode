---
id: "3796"
slug: "find-maximum-value-in-a-constrained-sequence"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","array"]
ac_rate: 64.32556613062029
likes: 15
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-maximum-value-in-a-constrained-sequence/"
leetcode_com_url: "https://leetcode.com/problems/find-maximum-value-in-a-constrained-sequence/"
---

# 3796. 找到带限制序列的最大值 / Find Maximum Value in a Constrained Sequence

## 中文题目

给你一个整数 `n`，一个二维整数数组 `restrictions`，以及一个长度为 `n - 1` 的整数数组 `diff`。你的任务是构造一个长度为 `n` 的序列，记为 `a[0], a[1], ..., a[n - 1]`，使其满足以下条件：

- `a[0]` 为 0。
- 序列中的所有元素都是 **非负整数** 。
- 对于每个下标 `i` (`0 <= i <= n - 2`)，满足 `abs(a[i] - a[i + 1]) <= diff[i]`。
- 对于每个 `restrictions[i] = [idx, maxVal]`，序列中位置 `idx` 的值不得超过 `maxVal`（即 `a[idx] <= maxVal`）。

你的目标是在满足上述所有条件的情况下，构造一个合法的序列并 **最大化** 该序列中的 **最大** 值。

返回一个整数，表示最优序列中出现的 **最大** 值。

**示例 1:**

**输入:** n = 10, restrictions = \[\[3,1\],\[8,1\]\], diff = \[2,2,3,1,4,5,1,1,2\]

**输出:** 6

**解释:**

- 序列 `a = [0, 2, 4, 1, 2, 6, 2, 1, 1, 3]` 满足给定的限制条件（`a[3] <= 1` 且 `a[8] <= 1`）。
- 序列中的最大值为 6。

**示例 2:**

**输入:** n = 8, restrictions = \[\[3,2\]\], diff = \[3,5,2,4,2,3,1\]

**输出:** 12

**解释:**

- 序列 `a = [0, 3, 3, 2, 6, 8, 11, 12]` 满足给定的限制条件（`a[3] <= 2`）。
- 序列中的最大值为 12。

**提示:**

- `2 <= n <= 105`
- `1 <= restrictions.length <= n - 1`
- `restrictions[i].length == 2`
- `restrictions[i] = [idx, maxVal]`
- `1 <= idx < n`
- `1 <= maxVal <= 106`
- `diff.length == n - 1`
- `1 <= diff[i] <= 10`
- `restrictions[i][0]` 的值是唯一的。

## English Statement

You are given an integer `n`, a 2D integer array `restrictions`, and an integer array `diff` of length `n - 1`. Your task is to construct a sequence of length `n`, denoted by `a[0], a[1], ..., a[n - 1]`, such that it satisfies the following conditions:

- `a[0]` is 0.
- All elements in the sequence are **non-negative**.
- For every index `i` (`0 <= i <= n - 2`), `abs(a[i] - a[i + 1]) <= diff[i]`.
- For each `restrictions[i] = [idx, maxVal]`, the value at position `idx` in the sequence must not exceed `maxVal` (i.e., `a[idx] <= maxVal`).

Your goal is to construct a valid sequence that **maximizes** the **largest** value within the sequence while satisfying all the above conditions.

Return an integer denoting the **largest** value present in such an optimal sequence.

**Example 1:**

**Input:** n = 10, restrictions = \[\[3,1\],\[8,1\]\], diff = \[2,2,3,1,4,5,1,1,2\]

**Output:** 6

**Explanation:**

- The sequence `a = [0, 2, 4, 1, 2, 6, 2, 1, 1, 3]` satisfies the given constraints (`a[3] <= 1` and `a[8] <= 1`).
- The maximum value in the sequence is 6.

**Example 2:**

**Input:** n = 8, restrictions = \[\[3,2\]\], diff = \[3,5,2,4,2,3,1\]

**Output:** 12

**Explanation:**

- The sequence `a = [0, 3, 3, 2, 6, 8, 11, 12]` satisfies the given constraints (`a[3] <= 2`).
- The maximum value in the sequence is 12.

**Constraints:**

- `2 <= n <= 105`
- `1 <= restrictions.length <= n - 1`
- `restrictions[i].length == 2`
- `restrictions[i] = [idx, maxVal]`
- `1 <= idx < n`
- `1 <= maxVal <= 106`
- `diff.length == n - 1`
- `1 <= diff[i] <= 10`
- The values of `restrictions[i][0]` are unique.

## Hints

- The problem can be solved greedily.
- Any restriction at index `i` also indirectly limits nearby positions due to the cumulative `diff` bounds.
- The maximum possible value at each index is the minimum of all bounds propagated from the left and from the right.
- Once all upper bounds are fixed, the answer is simply the maximum value among them.

## Similar Questions

- [最高建筑高度](https://leetcode.cn/problems/maximum-building-height/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def findMaxVal(self, n: int, restrictions: List[List[int]], diff: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int findMaxVal(int n, vector<vector<int>>& restrictions, vector<int>& diff) {
        
    }
};
```
