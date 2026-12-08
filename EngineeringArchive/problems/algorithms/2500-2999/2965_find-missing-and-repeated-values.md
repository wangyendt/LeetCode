---
id: "2965"
slug: "find-missing-and-repeated-values"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","hash-table","math","matrix"]
ac_rate: 83.32359081419624
likes: 33
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-missing-and-repeated-values/"
leetcode_com_url: "https://leetcode.com/problems/find-missing-and-repeated-values/"
---

# 2965. 找出缺失和重复的数字 / Find Missing and Repeated Values

## 中文题目

给你一个下标从 **0** 开始的二维整数矩阵 `grid`，大小为 `n * n` ，其中的值在 `[1, n2]` 范围内。除了 `a` 出现 **两次**，`b` **缺失** 之外，每个整数都 **恰好出现一次** 。

任务是找出重复的数字`a` 和缺失的数字 `b` 。

返回一个下标从 0 开始、长度为 `2` 的整数数组 `ans` ，其中 `ans[0]` 等于 `a` ，`ans[1]` 等于 `b` 。

**示例 1：**

```
输入：grid = [[1,3],[2,2]]
输出：[2,4]
解释：数字 2 重复，数字 4 缺失，所以答案是 [2,4] 。
```

**示例 2：**

```
输入：grid = [[9,1,7],[8,9,2],[3,4,6]]
输出：[9,5]
解释：数字 9 重复，数字 5 缺失，所以答案是 [9,5] 。
```

**提示：**

- `2 <= n == grid.length == grid[i].length <= 50`
- `1 <= grid[i][j] <= n * n`
- 对于所有满足`1 <= x <= n * n` 的 `x` ，恰好存在一个 `x` 与矩阵中的任何成员都不相等。
- 对于所有满足`1 <= x <= n * n` 的 `x` ，恰好存在一个 `x` 与矩阵中的两个成员相等。
- 除上述的两个之外，对于所有满足`1 <= x <= n * n` 的 `x` ，都恰好存在一对 `i, j` 满足 `0 <= i, j <= n - 1` 且 `grid[i][j] == x` 。

## English Statement

You are given a **0-indexed** 2D integer matrix `grid` of size `n * n` with values in the range `[1, n2]`. Each integer appears **exactly once** except `a` which appears **twice** and `b` which is **missing**. The task is to find the repeating and missing numbers `a` and `b`.

Return *a **0-indexed** integer array* `ans` *of size* `2` *where* `ans[0]` *equals to* `a` *and* `ans[1]` *equals to* `b`*.*

**Example 1:**

```
Input: grid = [[1,3],[2,2]]
Output: [2,4]
Explanation: Number 2 is repeated and number 4 is missing so the answer is [2,4].
```

**Example 2:**

```
Input: grid = [[9,1,7],[8,9,2],[3,4,6]]
Output: [9,5]
Explanation: Number 9 is repeated and number 5 is missing so the answer is [9,5].
```

**Constraints:**

- `2 <= n == grid.length == grid[i].length <= 50`
- `1 <= grid[i][j] <= n * n`
- For all `x` that `1 <= x <= n * n` there is exactly one `x` that is not equal to any of the grid members.
- For all `x` that `1 <= x <= n * n` there is exactly one `x` that is equal to exactly two of the grid members.
- For all `x` that `1 <= x <= n * n` except two of them there is exactly one pair of `i, j` that `0 <= i, j <= n - 1` and `grid[i][j] == x`.

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def findMissingAndRepeatedValues(self, grid: List[List[int]]) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> findMissingAndRepeatedValues(vector<vector<int>>& grid) {
        
    }
};
```
