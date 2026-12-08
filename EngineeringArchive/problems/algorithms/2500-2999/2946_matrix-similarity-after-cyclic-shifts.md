---
id: "2946"
slug: "matrix-similarity-after-cyclic-shifts"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","math","matrix","simulation"]
ac_rate: 72.32122013851063
likes: 25
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/matrix-similarity-after-cyclic-shifts/"
leetcode_com_url: "https://leetcode.com/problems/matrix-similarity-after-cyclic-shifts/"
---

# 2946. 循环移位后的矩阵相似检查 / Matrix Similarity After Cyclic Shifts

## 中文题目

给你一个**下标从 0 开始**且大小为 `m x n` 的整数矩阵 `mat` 和一个整数 `k` 。矩阵行的下标是从 0 开始的。

进行下面操作 `k` 次：

- **偶数行**（0, 2, 4, ...）循环向左移动。

![](https://assets.leetcode.com/uploads/2024/05/19/lshift.jpg)

- **奇数行**（1, 3, 5, ...）循环向右移动。

![](https://assets.leetcode.com/uploads/2024/05/19/rshift-stlone.jpg)

如果经过 `k` 步后的最终修改矩阵与原始矩阵相同，则返回 `true`，否则返回 `false`。

**示例 1：**

**输入：**mat = \[\[1,2,3\],\[4,5,6\],\[7,8,9\]\], k = 4

**输出：**false

**解释：**

在每一步中，行 0 和行 2（偶数下标）进行左移，行 1（奇数下标）进行右移。

![](https://assets.leetcode.com/uploads/2024/05/19/t1-2.jpg)

**示例 2：**

**输入：**mat = \[\[1,2,1,2\],\[5,5,5,5\],\[6,3,6,3\]\], k = 2

**输出：**true

**解释：**

![](https://assets.leetcode.com/uploads/2024/05/19/t1-3.jpg)

**示例 3：**

**输入：**mat = \[\[2,2\],\[2,2\]\], k = 3

**输出：**true

**解释：**

矩阵中的所有值都相等，即使进行循环移位，矩阵也会保持不变。

**提示：**

- `1 <= mat.length <= 25`
- `1 <= mat[i].length <= 25`
- `1 <= mat[i][j] <= 25`
- `1 <= k <= 50`

## English Statement

You are given an `m x n` integer matrix `mat` and an integer `k`. The matrix rows are 0-indexed.

The following process happens `k` times:

- **Even-indexed** rows (0, 2, 4, ...) are cyclically shifted to the left.

![](https://assets.leetcode.com/uploads/2024/05/19/lshift.jpg)

- **Odd-indexed** rows (1, 3, 5, ...) are cyclically shifted to the right.

![](https://assets.leetcode.com/uploads/2024/05/19/rshift-stlone.jpg)

Return `true` if the final modified matrix after `k` steps is identical to the original matrix, and `false` otherwise.

**Example 1:**

**Input:** mat = \[\[1,2,3\],\[4,5,6\],\[7,8,9\]\], k = 4

**Output:** false

**Explanation:**

In each step left shift is applied to rows 0 and 2 (even indices), and right shift to row 1 (odd index).

![](https://assets.leetcode.com/uploads/2024/05/19/t1-2.jpg)

**Example 2:**

**Input:** mat = \[\[1,2,1,2\],\[5,5,5,5\],\[6,3,6,3\]\], k = 2

**Output:** true

**Explanation:**

![](https://assets.leetcode.com/uploads/2024/05/19/t1-3.jpg)

**Example 3:**

**Input:** mat = \[\[2,2\],\[2,2\]\], k = 3

**Output:** true

**Explanation:**

As all the values are equal in the matrix, even after performing cyclic shifts the matrix will remain the same.

**Constraints:**

- `1 <= mat.length <= 25`
- `1 <= mat[i].length <= 25`
- `1 <= mat[i][j] <= 25`
- `1 <= k <= 50`

## Hints

- You can reduce `k` shifts to `(k % n)` shifts as after `n` shifts the matrix will become similar to the initial matrix.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def areSimilar(self, mat: List[List[int]], k: int) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool areSimilar(vector<vector<int>>& mat, int k) {
        
    }
};
```
