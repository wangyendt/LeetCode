---
id: "3462"
slug: "maximum-sum-with-at-most-k-elements"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","array","matrix","sorting","heap-priority-queue"]
ac_rate: 60.63924501424501
likes: 14
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximum-sum-with-at-most-k-elements/"
leetcode_com_url: "https://leetcode.com/problems/maximum-sum-with-at-most-k-elements/"
---

# 3462. 提取至多 K 个元素的最大总和 / Maximum Sum With at Most K Elements

## 中文题目

给你一个大小为 `n x m` 的二维矩阵 `grid` ，以及一个长度为 `n` 的整数数组 `limits` ，和一个整数 `k` 。你的目标是从矩阵 `grid` 中提取出 **至多** `k` 个元素，并计算这些元素的最大总和，提取时需满足以下限制**：**

- 从 `grid` 的第 `i` 行提取的元素数量不超过 `limits[i]` 。

返回最大总和。

**示例 1：**

**输入：**grid = \[\[1,2\],\[3,4\]\], limits = \[1,2\], k = 2

**输出：**7

**解释：**

- 从第 2 行提取至多 2 个元素，取出 4 和 3 。
- 至多提取 2 个元素时的最大总和 `4 + 3 = 7` 。

**示例 2：**

**输入：**grid = \[\[5,3,7\],\[8,2,6\]\], limits = \[2,2\], k = 3

**输出：**21

**解释：**

- 从第 1 行提取至多 2 个元素，取出 7 。
- 从第 2 行提取至多 2 个元素，取出 8 和 6 。
- 至多提取 3 个元素时的最大总和 `7 + 8 + 6 = 21` 。

**提示：**

- `n == grid.length == limits.length`
- `m == grid[i].length`
- `1 <= n, m <= 500`
- `0 <= grid[i][j] <= 105`
- `0 <= limits[i] <= m`
- `0 <= k <= min(n * m, sum(limits))`

## English Statement

You are given a 2D integer matrix `grid` of size `n x m`, an integer array `limits` of length `n`, and an integer `k`. The task is to find the **maximum sum** of **at most** `k` elements from the matrix `grid` such that:

- The number of elements taken from the `ith` row of `grid` does not exceed `limits[i]`.

Return the **maximum sum**.

**Example 1:**

**Input:** grid = \[\[1,2\],\[3,4\]\], limits = \[1,2\], k = 2

**Output:** 7

**Explanation:**

- From the second row, we can take at most 2 elements. The elements taken are 4 and 3.
- The maximum possible sum of at most 2 selected elements is `4 + 3 = 7`.

**Example 2:**

**Input:** grid = \[\[5,3,7\],\[8,2,6\]\], limits = \[2,2\], k = 3

**Output:** 21

**Explanation:**

- From the first row, we can take at most 2 elements. The element taken is 7.
- From the second row, we can take at most 2 elements. The elements taken are 8 and 6.
- The maximum possible sum of at most 3 selected elements is `7 + 8 + 6 = 21`.

**Constraints:**

- `n == grid.length == limits.length`
- `m == grid[i].length`
- `1 <= n, m <= 500`
- `0 <= grid[i][j] <= 105`
- `0 <= limits[i] <= m`
- `0 <= k <= min(n * m, sum(limits))`

## Hints

- Sort each row in descending order and extract the top `limits[i]` elements.
- Use a max-heap to efficiently pick the largest `k` elements across all rows.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maxSum(self, grid: List[List[int]], limits: List[int], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long maxSum(vector<vector<int>>& grid, vector<int>& limits, int k) {
        
    }
};
```
