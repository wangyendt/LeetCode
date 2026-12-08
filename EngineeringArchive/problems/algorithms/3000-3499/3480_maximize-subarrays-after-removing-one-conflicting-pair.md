---
id: "3480"
slug: "maximize-subarrays-after-removing-one-conflicting-pair"
difficulty: "Hard"
category: "Algorithms"
tags: ["segment-tree","array","enumeration","prefix-sum"]
ac_rate: 65.3030445847865
likes: 34
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximize-subarrays-after-removing-one-conflicting-pair/"
leetcode_com_url: "https://leetcode.com/problems/maximize-subarrays-after-removing-one-conflicting-pair/"
---

# 3480. 删除一个冲突对后最大子数组数目 / Maximize Subarrays After Removing One Conflicting Pair

## 中文题目

给你一个整数 `n`，表示一个包含从 `1` 到 `n` 按顺序排列的整数数组 `nums`。此外，给你一个二维数组 `conflictingPairs`，其中 `conflictingPairs[i] = [a, b]` 表示 `a` 和 `b` 形成一个冲突对。

从 `conflictingPairs` 中删除 **恰好** 一个元素。然后，计算数组 `nums` 中的非空子数组数量，这些子数组都不能同时包含任何剩余冲突对 `[a, b]` 中的 `a` 和 `b`。

返回删除 **恰好** 一个冲突对后可能得到的 **最大** 子数组数量。

**子数组** 是数组中一个连续的 **非空** 元素序列。

**示例 1**

**输入：** n = 4, conflictingPairs = \[\[2,3\],\[1,4\]\]

**输出：** 9

**解释：**

- 从 `conflictingPairs` 中删除 `[2, 3]`。现在，`conflictingPairs = [[1, 4]]`。
- 在 `nums` 中，存在 9 个子数组，其中 `[1, 4]` 不会一起出现。它们分别是 `[1]`，`[2]`，`[3]`，`[4]`，`[1, 2]`，`[2, 3]`，`[3, 4]`，`[1, 2, 3]` 和 `[2, 3, 4]`。
- 删除 `conflictingPairs` 中一个元素后，能够得到的最大子数组数量是 9。

**示例 2**

**输入：** n = 5, conflictingPairs = \[\[1,2\],\[2,5\],\[3,5\]\]

**输出：** 12

**解释：**

- 从 `conflictingPairs` 中删除 `[1, 2]`。现在，`conflictingPairs = [[2, 5], [3, 5]]`。
- 在 `nums` 中，存在 12 个子数组，其中 `[2, 5]` 和 `[3, 5]` 不会同时出现。
- 删除 `conflictingPairs` 中一个元素后，能够得到的最大子数组数量是 12。

**提示：**

- `2 <= n <= 105`
- `1 <= conflictingPairs.length <= 2 * n`
- `conflictingPairs[i].length == 2`
- `1 <= conflictingPairs[i][j] <= n`
- `conflictingPairs[i][0] != conflictingPairs[i][1]`

## English Statement

You are given an integer `n` which represents an array `nums` containing the numbers from 1 to `n` in order. Additionally, you are given a 2D array `conflictingPairs`, where `conflictingPairs[i] = [a, b]` indicates that `a` and `b` form a conflicting pair.

Remove **exactly** one element from `conflictingPairs`. Afterward, count the number of non-empty subarrays of `nums` which do not contain both `a` and `b` for any remaining conflicting pair `[a, b]`.

Return the **maximum** number of subarrays possible after removing **exactly** one conflicting pair.

**Example 1:**

**Input:** n = 4, conflictingPairs = \[\[2,3\],\[1,4\]\]

**Output:** 9

**Explanation:**

- Remove `[2, 3]` from `conflictingPairs`. Now, `conflictingPairs = [[1, 4]]`.
- There are 9 subarrays in `nums` where `[1, 4]` do not appear together. They are `[1]`, `[2]`, `[3]`, `[4]`, `[1, 2]`, `[2, 3]`, `[3, 4]`, `[1, 2, 3]` and `[2, 3, 4]`.
- The maximum number of subarrays we can achieve after removing one element from `conflictingPairs` is 9.

**Example 2:**

**Input:** n = 5, conflictingPairs = \[\[1,2\],\[2,5\],\[3,5\]\]

**Output:** 12

**Explanation:**

- Remove `[1, 2]` from `conflictingPairs`. Now, `conflictingPairs = [[2, 5], [3, 5]]`.
- There are 12 subarrays in `nums` where `[2, 5]` and `[3, 5]` do not appear together.
- The maximum number of subarrays we can achieve after removing one element from `conflictingPairs` is 12.

**Constraints:**

- `2 <= n <= 105`
- `1 <= conflictingPairs.length <= 2 * n`
- `conflictingPairs[i].length == 2`
- `1 <= conflictingPairs[i][j] <= n`
- `conflictingPairs[i][0] != conflictingPairs[i][1]`

## Hints

- Let `f[i]` (where `i = 1, 2, 3, ..., n`) be the end index of the longest valid subarray (without any conflicting pair) starting at index `i`.
- The answer is: `sigma(f[i] - i + 1) for i in [1..n]`, which simplifies to: `sigma(f[i]) - n * (n + 1) / 2 + n`.
- Focus on maintaining `f[i]`.
- If we have a conflicting pair `(x, y)` with `x < y`: 1. Sort the conflicting pairs by `y` values in non-increasing order. 2. Update each prefix of the `f` array accordingly.
- Use a segment tree or another suitable data structure to maintain the range update and sum query efficiently.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maxSubarrays(self, n: int, conflictingPairs: List[List[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long maxSubarrays(int n, vector<vector<int>>& conflictingPairs) {
        
    }
};
```
