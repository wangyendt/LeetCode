---
id: "2661"
slug: "first-completely-painted-row-or-column"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","hash-table","matrix"]
ac_rate: 60.00268738942512
likes: 83
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/first-completely-painted-row-or-column/"
leetcode_com_url: "https://leetcode.com/problems/first-completely-painted-row-or-column/"
---

# 2661. 找出叠涂元素 / First Completely Painted Row or Column

## 中文题目

给你一个下标从 **0** 开始的整数数组 `arr` 和一个 `m x n` 的整数 **矩阵** `mat` 。`arr` 和 `mat` 都包含范围 `[1，m * n]` 内的 **所有** 整数。

从下标 `0` 开始遍历 `arr` 中的每个下标 `i` ，并将包含整数 `arr[i]` 的 `mat` 单元格涂色。

请你找出 `arr` 中第一个使得 `mat` 的某一行或某一列都被涂色的元素，并返回其下标 `i` 。

**示例 1：**

![image explanation for example 1](https://assets.leetcode.com/uploads/2023/01/18/grid1.jpg)

```
输入：arr = [1,3,4,2], mat = [[1,4],[2,3]]
输出：2
解释：遍历如上图所示，arr[2] 在矩阵中的第一行或第二列上都被涂色。
```

**示例 2：**

![image explanation for example 2](https://assets.leetcode.com/uploads/2023/01/18/grid2.jpg)

```
输入：arr = [2,8,7,4,1,3,5,6,9], mat = [[3,2,5],[1,4,6],[8,7,9]]
输出：3
解释：遍历如上图所示，arr[3] 在矩阵中的第二列上都被涂色。
```

**提示：**

- `m == mat.length`
- `n = mat[i].length`
- `arr.length == m * n`
- `1 <= m, n <= 105`
- `1 <= m * n <= 105`
- `1 <= arr[i], mat[r][c] <= m * n`
- `arr` 中的所有整数 **互不相同**
- `mat` 中的所有整数 **互不相同**

## English Statement

You are given a **0-indexed** integer array `arr`, and an `m x n` integer **matrix** `mat`. `arr` and `mat` both contain **all** the integers in the range `[1, m * n]`.

Go through each index `i` in `arr` starting from index `0` and paint the cell in `mat` containing the integer `arr[i]`.

Return *the smallest index* `i` *at which either a row or a column will be completely painted in* `mat`.

**Example 1:**

![](image%20explanation%20for%20example%201)![image explanation for example 1](https://assets.leetcode.com/uploads/2023/01/18/grid1.jpg)

```
Input: arr = [1,3,4,2], mat = [[1,4],[2,3]]
Output: 2
Explanation: The moves are shown in order, and both the first row and second column of the matrix become fully painted at arr[2].
```

**Example 2:**

![image explanation for example 2](https://assets.leetcode.com/uploads/2023/01/18/grid2.jpg)

```
Input: arr = [2,8,7,4,1,3,5,6,9], mat = [[3,2,5],[1,4,6],[8,7,9]]
Output: 3
Explanation: The second column becomes fully painted at arr[3].
```

**Constraints:**

- `m == mat.length`
- `n = mat[i].length`
- `arr.length == m * n`
- `1 <= m, n <= 105`
- `1 <= m * n <= 105`
- `1 <= arr[i], mat[r][c] <= m * n`
- All the integers of `arr` are **unique**.
- All the integers of `mat` are **unique**.

## Hints

- Can we use a frequency array?
- Pre-process the positions of the values in the matrix.
- Traverse the array and increment the corresponding row and column frequency using the pre-processed positions.
- If the row frequency becomes equal to the number of columns, or vice-versa return the current index.

## Similar Questions

- [检查是否每一行每一列都包含全部整数](https://leetcode.cn/problems/check-if-every-row-and-column-contains-all-numbers/) (Easy)
- [行和列中一和零的差值](https://leetcode.cn/problems/difference-between-ones-and-zeros-in-row-and-column/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def firstCompleteIndex(self, arr: List[int], mat: List[List[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int firstCompleteIndex(vector<int>& arr, vector<vector<int>>& mat) {
        
    }
};
```
