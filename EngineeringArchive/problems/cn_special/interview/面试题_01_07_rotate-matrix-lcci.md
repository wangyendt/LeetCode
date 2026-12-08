---
id: "面试题 01.07"
slug: "rotate-matrix-lcci"
difficulty: "Medium"
category: "LCCI"
tags: ["array","math","matrix"]
ac_rate: 71.65737426468472
likes: 309
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/rotate-matrix-lcci/"
leetcode_com_url: "https://leetcode.com/problems/rotate-matrix-lcci/"
---

# 面试题 01.07. 旋转矩阵 / Rotate Matrix LCCI

## 中文题目

给你一幅由 `N × N` 矩阵表示的图像，其中每个像素的大小为 4 字节。请你设计一种算法，将图像旋转 90 度。

不占用额外内存空间能否做到？

**示例 1：**

```
给定 matrix = 
[
  [1,2,3],
  [4,5,6],
  [7,8,9]
],

原地旋转输入矩阵，使其变为:
[
  [7,4,1],
  [8,5,2],
  [9,6,3]
]
```

**示例 2：**

```
给定 matrix =
[
  [ 5, 1, 9,11],
  [ 2, 4, 8,10],
  [13, 3, 6, 7],
  [15,14,12,16]
], 

原地旋转输入矩阵，使其变为:
[
  [15,13, 2, 5],
  [14, 3, 4, 1],
  [12, 6, 8, 9],
  [16, 7,10,11]
]
```

**注意**：本题与主站 48 题相同：[https://leetcode.cn/problems/rotate-image/](https://leetcode.cn/problems/rotate-image/)

## English Statement

Given an image represented by an N x N matrix, where each pixel in the image is 4 bytes, write a method to rotate the image by 90 degrees. Can you do this in place?

**Example 1:**

```
Given matrix = 
[
  [1,2,3],
  [4,5,6],
  [7,8,9]
],

Rotate the matrix in place. It becomes:
[
  [7,4,1],
  [8,5,2],
  [9,6,3]
]
```

**Example 2:**

```
Given matrix =
[
  [ 5, 1, 9,11],
  [ 2, 4, 8,10],
  [13, 3, 6, 7],
  [15,14,12,16]
], 

Rotate the matrix in place. It becomes:
[
  [15,13, 2, 5],
  [14, 3, 4, 1],
  [12, 6, 8, 9],
  [16, 7,10,11]
]
```

## Hints

- 尝试逐层思考。你能旋转某个特定图层吗？
- 旋转一个特定的层只意味着在4个数组中交换值。如果要求你在2个数组中交换值，你能做到吗？你能把它扩展到4个数组吗？

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    void rotate(vector<vector<int>>& matrix) {
        
    }
};
```
