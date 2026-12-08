---
id: "1886"
slug: "determine-whether-matrix-can-be-obtained-by-rotation"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","matrix"]
ac_rate: 66.18033103981873
likes: 58
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/determine-whether-matrix-can-be-obtained-by-rotation/"
leetcode_com_url: "https://leetcode.com/problems/determine-whether-matrix-can-be-obtained-by-rotation/"
---

# 1886. 判断矩阵经轮转后是否一致 / Determine Whether Matrix Can Be Obtained By Rotation

## 中文题目

给你两个大小为 `n x n` 的二进制矩阵 `mat` 和 `target` 。现 **以 90 度顺时针轮转** 矩阵 `mat` 中的元素 **若干次** ，如果能够使 `mat` 与 `target` 一致，返回 `true` ；否则，返回 `false` *。*

**示例 1：**

![](https://assets.leetcode.com/uploads/2021/05/20/grid3.png)

```
输入：mat = [[0,1],[1,0]], target = [[1,0],[0,1]]
输出：true
解释：顺时针轮转 90 度一次可以使 mat 和 target 一致。
```

**示例 2：**

![](https://assets.leetcode.com/uploads/2021/05/20/grid4.png)

```
输入：mat = [[0,1],[1,1]], target = [[1,0],[0,1]]
输出：false
解释：无法通过轮转矩阵中的元素使 equal 与 target 一致。
```

**示例 3：**

![](https://assets.leetcode.com/uploads/2021/05/26/grid4.png)

```
输入：mat = [[0,0,0],[0,1,0],[1,1,1]], target = [[1,1,1],[0,1,0],[0,0,0]]
输出：true
解释：顺时针轮转 90 度两次可以使 mat 和 target 一致。
```

**提示：**

- `n == mat.length == target.length`
- `n == mat[i].length == target[i].length`
- `1 <= n <= 10`
- `mat[i][j]` 和 `target[i][j]` 不是 `0` 就是 `1`

## English Statement

Given two `n x n` binary matrices `mat` and `target`, return `true` *if it is possible to make* `mat` *equal to* `target` *by **rotating*** `mat` *in **90-degree increments**, or* `false` *otherwise.*

**Example 1:**

![](https://assets.leetcode.com/uploads/2021/05/20/grid3.png)

```
Input: mat = [[0,1],[1,0]], target = [[1,0],[0,1]]
Output: true
Explanation: We can rotate mat 90 degrees clockwise to make mat equal target.
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2021/05/20/grid4.png)

```
Input: mat = [[0,1],[1,1]], target = [[1,0],[0,1]]
Output: false
Explanation: It is impossible to make mat equal to target by rotating mat.
```

**Example 3:**

![](https://assets.leetcode.com/uploads/2021/05/26/grid4.png)

```
Input: mat = [[0,0,0],[0,1,0],[1,1,1]], target = [[1,1,1],[0,1,0],[0,0,0]]
Output: true
Explanation: We can rotate mat 90 degrees clockwise two times to make mat equal target.
```

**Constraints:**

- `n == mat.length == target.length`
- `n == mat[i].length == target[i].length`
- `1 <= n <= 10`
- `mat[i][j]` and `target[i][j]` are either `0` or `1`.

## Hints

- What is the maximum number of rotations you have to check?
- Is there a formula you can use to rotate a matrix 90 degrees?

## Similar Questions

- [旋转图像](https://leetcode.cn/problems/rotate-image/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def findRotation(self, mat: List[List[int]], target: List[List[int]]) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool findRotation(vector<vector<int>>& mat, vector<vector<int>>& target) {
        
    }
};
```
