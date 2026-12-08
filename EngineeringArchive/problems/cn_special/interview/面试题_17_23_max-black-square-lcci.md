---
id: "面试题 17.23"
slug: "max-black-square-lcci"
difficulty: "Medium"
category: "LCCI"
tags: ["array","dynamic-programming","matrix"]
ac_rate: 39.05937767627748
likes: 60
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/max-black-square-lcci/"
leetcode_com_url: "https://leetcode.com/problems/max-black-square-lcci/"
---

# 面试题 17.23. 最大黑方阵 / Max Black Square LCCI

## 中文题目

给定一个方阵，其中每个单元(像素)非黑即白。设计一个算法，找出 4 条边皆为黑色像素的最大子方阵。

返回一个数组 `[r, c, size]` ，其中 `r`, `c` 分别代表子方阵左上角的行号和列号，`size` 是子方阵的边长。若有多个满足条件的子方阵，返回 `r` 最小的，若 `r` 相同，返回 `c` 最小的子方阵。若无满足条件的子方阵，返回空数组。

**示例 1：**

```
输入：
[
   [1,0,1],
   [0,0,1],
   [0,0,1]
]
输出：[1,0,2]
解释：输入中 0 代表黑色，1 代表白色，标粗的元素即为满足条件的最大子方阵
```

**示例 2：**

```
输入：
[
   [0,1,1],
   [1,0,1],
   [1,1,0]
]
输出：[0,0,1]
```

**提示：**

- `matrix.length == matrix[0].length <= 200`

## English Statement

Imagine you have a square matrix, where each cell (pixel) is either black or white Design an algorithm to find the maximum subsquare such that all four borders are filled with black pixels.

Return an array `[r, c, size]`, where `r`, `c` are the row number and the column number of the subsquare's upper left corner respectively, and `size` is the side length of the subsquare. If there are more than one answers, return the one that has smallest `r`. If there are more than one answers that have the same `r`, return the one that has smallest `c`. If there's no answer, return an empty array.

**Example 1:**

```
Input:
[
   [1,0,1],
   [0,0,1],
   [0,0,1]
]
Output: [1,0,2]
Explanation: 0 represents black, and 1 represents white, bold elements in the input is the answer.
```

**Example 2:**

```
Input:
[
   [0,1,1],
   [1,0,1],
   [1,1,0]
]
Output: [0,0,1]
```

**Note:**

- `matrix.length == matrix[0].length <= 200`

## Hints

- 从蛮力解法开始。你能先试试最大的正方形吗?
- 最大的正方形是N×N。所以你先试一下该正方形，如果可行，那么你便知道已经找到了最佳正方形。否则，可以尝试下一个最小的正方形。
- 描述蛮力解法的时间复杂度。
- 你能通过预处理来优化这个解决方案吗？
- 你应该能在O(N^3)时间内完成，其中N是正方形一边的长度。
- 当你检查一个特定的正方形是否有效时（所有边框为黑色），需要检查在一个坐标的上面（或下面）和这个坐标的左边（或右边）有多少个黑色像素。你能预先计算出给定单元格上面和左边的黑色像素的数量吗？

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def findSquare(self, matrix: List[List[int]]) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> findSquare(vector<vector<int>>& matrix) {
        
    }
};
```
