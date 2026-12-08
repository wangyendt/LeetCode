---
id: "118"
slug: "pascals-triangle"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","dynamic-programming"]
ac_rate: 77.8261033596987
likes: 1404
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/pascals-triangle/"
leetcode_com_url: "https://leetcode.com/problems/pascals-triangle/"
---

# 118. 杨辉三角 / Pascal's Triangle

## 中文题目

给定一个非负整数 `numRows`。

返回「杨辉三角」的前 `numRows` 行。

在**「杨辉三角」**中，每个数是它左上方和右上方的数的和。

![](https://pic.leetcode.cn/1626927345-DZmfxB-PascalTriangleAnimated2.gif)

**示例 1:**

```
输入: numRows = 5
输出: [[1],[1,1],[1,2,1],[1,3,3,1],[1,4,6,4,1]]
```

**示例 2:**

```
输入: numRows = 1
输出: [[1]]
```

**提示:**

- `1 <= numRows <= 30`

## English Statement

You are given an integer `numRows`.

Return the first `numRows` of **Pascal's triangle**.

In **Pascal's triangle**, each number is the sum of the two numbers directly above it and the first and last number on each row must be equal to 1, as shown below:

![](https://upload.wikimedia.org/wikipedia/commons/0/0d/PascalTriangleAnimated2.gif)

**Example 1:**

```
Input: numRows = 5
Output: [[1],[1,1],[1,2,1],[1,3,3,1],[1,4,6,4,1]]
```

**Example 2:**

```
Input: numRows = 1
Output: [[1]]
```

**Constraints:**

- `1 <= numRows <= 30`

## Hints

_No hints available._

## Similar Questions

- [杨辉三角 II](https://leetcode.cn/problems/pascals-triangle-ii/) (Easy)
- [判断操作后字符串中的数字是否相等 II](https://leetcode.cn/problems/check-if-digits-are-equal-in-string-after-operations-ii/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def generate(self, numRows: int) -> list[list[int]]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<vector<int>> generate(int numRows) {
        
    }
};
```
