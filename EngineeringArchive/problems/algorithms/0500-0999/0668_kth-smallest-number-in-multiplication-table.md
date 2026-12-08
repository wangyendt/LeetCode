---
id: "668"
slug: "kth-smallest-number-in-multiplication-table"
difficulty: "Hard"
category: "Algorithms"
tags: ["math","binary-search"]
ac_rate: 60.175589446531205
likes: 408
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/kth-smallest-number-in-multiplication-table/"
leetcode_com_url: "https://leetcode.com/problems/kth-smallest-number-in-multiplication-table/"
---

# 668. 乘法表中第k小的数 / Kth Smallest Number in Multiplication Table

## 中文题目

几乎每一个人都用 [乘法表](https://baike.baidu.com/item/%E4%B9%98%E6%B3%95%E8%A1%A8)。但是你能在乘法表中快速找到第 `k` 小的数字吗？

乘法表是大小为 `m x n` 的一个整数矩阵，其中 `mat[i][j] == i * j`（下标从 **1** 开始）。

给你三个整数 `m`、`n` 和 `k`，请你在大小为 `m x n` 的乘法表中，找出并返回第 `k` 小的数字。

**示例 1：**

![](https://assets.leetcode.com/uploads/2021/05/02/multtable1-grid.jpg)

```
输入：m = 3, n = 3, k = 5
输出：3
解释：第 5 小的数字是 3 。
```

**示例 2：**

![](https://assets.leetcode.com/uploads/2021/05/02/multtable2-grid.jpg)

```
输入：m = 2, n = 3, k = 6
输出：6
解释：第 6 小的数字是 6 。
```

**提示：**

- `1 <= m, n <= 3 * 104`
- `1 <= k <= m * n`

## English Statement

Nearly everyone has used the [Multiplication Table](https://en.wikipedia.org/wiki/Multiplication_table). The multiplication table of size `m x n` is an integer matrix `mat` where `mat[i][j] == i * j` (**1-indexed**).

Given three integers `m`, `n`, and `k`, return *the* `kth` *smallest element in the* `m x n` *multiplication table*.

**Example 1:**

![](https://assets.leetcode.com/uploads/2021/05/02/multtable1-grid.jpg)

```
Input: m = 3, n = 3, k = 5
Output: 3
Explanation: The 5th smallest number is 3.
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2021/05/02/multtable2-grid.jpg)

```
Input: m = 2, n = 3, k = 6
Output: 6
Explanation: The 6th smallest number is 6.
```

**Constraints:**

- `1 <= m, n <= 3 * 104`
- `1 <= k <= m * n`

## Hints

_No hints available._

## Similar Questions

- [有序矩阵中第 K 小的元素](https://leetcode.cn/problems/kth-smallest-element-in-a-sorted-matrix/) (Medium)
- [找出第 K 小的数对距离](https://leetcode.cn/problems/find-k-th-smallest-pair-distance/) (Hard)
- [第 K 个最小的质数分数](https://leetcode.cn/problems/k-th-smallest-prime-fraction/) (Medium)
- [吃掉所有谷子的最短时间](https://leetcode.cn/problems/minimum-time-to-eat-all-grains/) (Hard)
- [单面值组合的第 K 小金额](https://leetcode.cn/problems/kth-smallest-amount-with-single-denomination-combination/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def findKthNumber(self, m: int, n: int, k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int findKthNumber(int m, int n, int k) {
        
    }
};
```
