---
id: "1901"
slug: "find-a-peak-element-ii"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","binary-search","matrix"]
ac_rate: 57.50047476822678
likes: 200
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-a-peak-element-ii/"
leetcode_com_url: "https://leetcode.com/problems/find-a-peak-element-ii/"
---

# 1901. 寻找峰值 II / Find a Peak Element II

## 中文题目

一个 2D 网格中的 **峰值** 是指那些 **严格大于** 其相邻格子(上、下、左、右)的元素。

给你一个 **从 0 开始编号** 的 `m x n` 矩阵 `mat` ，其中任意两个相邻格子的值都 **不相同** 。找出 **任意一个 峰值** `mat[i][j]` 并 **返回其位置** `[i,j]` 。

你可以假设整个矩阵周边环绕着一圈值为 `-1` 的格子。

要求必须写出时间复杂度为 `O(m log(n))` 或 `O(n log(m))` 的算法

**示例 1:**

![](https://assets.leetcode.com/uploads/2021/06/08/1.png)

```
输入: mat = [[1,4],[3,2]]
输出: [0,1]
解释: 3 和 4 都是峰值，所以[1,0]和[0,1]都是可接受的答案。
```

**示例 2:**

**![](https://assets.leetcode.com/uploads/2021/06/07/3.png)**

```
输入: mat = [[10,20,15],[21,30,14],[7,16,32]]
输出: [1,1]
解释: 30 和 32 都是峰值，所以[1,1]和[2,2]都是可接受的答案。
```

**提示：**

- `m == mat.length`
- `n == mat[i].length`
- `1 <= m, n <= 500`
- `1 <= mat[i][j] <= 105`
- 任意两个相邻元素均不相等.

## English Statement

A **peak** element in a 2D grid is an element that is **strictly greater** than all of its **adjacent** neighbors to the left, right, top, and bottom.

Given a **0-indexed** `m x n` matrix `mat` where **no two adjacent cells are equal**, find **any** peak element `mat[i][j]` and return *the length 2 array* `[i,j]`.

You may assume that the entire matrix is surrounded by an **outer perimeter** with the value `-1` in each cell.

You must write an algorithm that runs in `O(m log(n))` or `O(n log(m))` time.

**Example 1:**

![](https://assets.leetcode.com/uploads/2021/06/08/1.png)

```
Input: mat = [[1,4],[3,2]]
Output: [0,1]
Explanation: Both 3 and 4 are peak elements so [1,0] and [0,1] are both acceptable answers.
```

**Example 2:**

**![](https://assets.leetcode.com/uploads/2021/06/07/3.png)**

```
Input: mat = [[10,20,15],[21,30,14],[7,16,32]]
Output: [1,1]
Explanation: Both 30 and 32 are peak elements so [1,1] and [2,2] are both acceptable answers.
```

**Constraints:**

- `m == mat.length`
- `n == mat[i].length`
- `1 <= m, n <= 500`
- `1 <= mat[i][j] <= 105`
- No two adjacent cells are equal.

## Hints

- Let's assume that the width of the array is bigger than the height, otherwise, we will split in another direction.
- Split the array into three parts: central column left side and right side.
- Go through the central column and two neighbor columns and look for maximum.
- If it's in the central column - this is our peak.
- If it's on the left side, run this algorithm on subarray left\_side + central\_column.
- If it's on the right side, run this algorithm on subarray right\_side + central\_column

## Similar Questions

- [寻找峰值](https://leetcode.cn/problems/find-peak-element/) (Medium)
- [找出峰值](https://leetcode.cn/problems/find-the-peaks/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def findPeakGrid(self, mat: list[list[int]]) -> list[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> findPeakGrid(vector<vector<int>>& mat) {
        
    }
};
```
