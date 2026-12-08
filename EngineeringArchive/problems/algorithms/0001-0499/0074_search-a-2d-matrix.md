---
id: "74"
slug: "search-a-2d-matrix"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","binary-search","matrix"]
ac_rate: 52.428680081585135
likes: 1204
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/search-a-2d-matrix/"
leetcode_com_url: "https://leetcode.com/problems/search-a-2d-matrix/"
---

# 74. 搜索二维矩阵 / Search a 2D Matrix

## 中文题目

给你一个满足下述两条属性的 `m x n` 整数矩阵：

- 每行中的整数从左到右按非严格递增顺序排列。
- 每行的第一个整数大于前一行的最后一个整数。

给你一个整数 `target` ，如果 `target` 在矩阵中，返回 `true` ；否则，返回 `false` 。

你必须编写一个时间复杂度为 `O(log(m * n))` 的解决方案。

**示例 1：**

![](https://assets.leetcode.com/uploads/2020/10/05/mat.jpg)

```
输入：matrix = [[1,3,5,7],[10,11,16,20],[23,30,34,60]], target = 3
输出：true
```

**示例 2：**

![](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2020/11/25/mat2.jpg)

```
输入：matrix = [[1,3,5,7],[10,11,16,20],[23,30,34,60]], target = 13
输出：false
```

**提示：**

- `m == matrix.length`
- `n == matrix[i].length`
- `1 <= m, n <= 100`
- `-104 <= matrix[i][j], target <= 104`

## English Statement

You are given an `m x n` integer matrix `matrix` with the following two properties:

- Each row is sorted in non-decreasing order.
- The first integer of each row is greater than the last integer of the previous row.

Given an integer `target`, return `true` *if* `target` *is in* `matrix` *or* `false` *otherwise*.

You must write a solution in `O(log(m * n))` time complexity.

**Example 1:**

![](https://assets.leetcode.com/uploads/2020/10/05/mat.jpg)

```
Input: matrix = [[1,3,5,7],[10,11,16,20],[23,30,34,60]], target = 3
Output: true
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2020/10/05/mat2.jpg)

```
Input: matrix = [[1,3,5,7],[10,11,16,20],[23,30,34,60]], target = 13
Output: false
```

**Constraints:**

- `m == matrix.length`
- `n == matrix[i].length`
- `1 <= m, n <= 100`
- `-104 <= matrix[i][j], target <= 104`

## Hints

_No hints available._

## Similar Questions

- [搜索二维矩阵 II](https://leetcode.cn/problems/search-a-2d-matrix-ii/) (Medium)
- [根据限制分割消息](https://leetcode.cn/problems/split-message-based-on-limit/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool searchMatrix(vector<vector<int>>& matrix, int target) {
        
    }
};
```
