---
id: "面试题 10.09"
slug: "sorted-matrix-search-lcci"
difficulty: "Medium"
category: "LCCI"
tags: ["array","binary-search","divide-and-conquer","matrix"]
ac_rate: 44.40015555123469
likes: 70
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/sorted-matrix-search-lcci/"
leetcode_com_url: "https://leetcode.com/problems/sorted-matrix-search-lcci/"
---

# 面试题 10.09. 排序矩阵查找 / Sorted Matrix Search LCCI

## 中文题目

给定 M×N 矩阵，每一行、每一列都按升序排列，请编写代码找出某元素。

**示例：**

现有矩阵 matrix 如下：

```
[
  [1,   4,  7, 11, 15],
  [2,   5,  8, 12, 19],
  [3,   6,  9, 16, 22],
  [10, 13, 14, 17, 24],
  [18, 21, 23, 26, 30]
]
```

给定 target = `5`，返回 `true`。

给定 target = `20`，返回 `false`。

## English Statement

Given an M x N matrix in which each row and each column is sorted in ascending order, write a method to find an element.

**Example:**

Given matrix:

```
[
  [1,   4,  7, 11, 15],
  [2,   5,  8, 12, 19],
  [3,   6,  9, 16, 22],
  [10, 13, 14, 17, 24],
  [18, 21, 23, 26, 30]
]
```

Given target = 5, return `true.`

Given target = 20, return `false.`

## Hints

- 先试试一种简单解法。但希望不要太简单。你应该能够借助矩阵是有序的这一实际情况。
- 可以在每一行进行二进制搜索。这需要多长时间？怎样才能做得更好？
- 如果你正在考虑某个特定列，是否有办法快速消除该列（至少在某些情况下）？
- 由于每列都进行了排序，因此如果该值小于此列中的最小值，则可知该值不能位于此列中。除此以外还能告诉你什么？
- 如果值x小于列的开头，那么它也不能在右边的任何列中。
- 考虑行中的上一个提示。
- 如果我们试图使用一个数组来记录它，会发生什么？这有什么优点和缺点呢？
- 可以使用前面的提示在行和列上向上、向下、向左和向右移动吗？
- 另一种方法是，如果你沿着单元格画一个矩形一直延伸到底部，那么矩阵右坐标所在的单元格将大于这个矩形中所有的单元格。
- 每个单元格的数会小于其下方和右侧的所有数，会大于其上方和左侧的所有数。如果我们想在第一轮排除最多元素，应该将x与哪个元素进行比较？
- 如果将x与矩阵中的中心元素进行比较，我们可以排除大约四分之一的元素。

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool searchMatrix(vector<vector<int>>& matrix, int target) {

    }
};
```
