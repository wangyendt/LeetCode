---
id: "1240"
slug: "tiling-a-rectangle-with-the-fewest-squares"
difficulty: "Hard"
category: "Algorithms"
tags: ["backtracking"]
ac_rate: 63.429648724558504
likes: 235
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/tiling-a-rectangle-with-the-fewest-squares/"
leetcode_com_url: "https://leetcode.com/problems/tiling-a-rectangle-with-the-fewest-squares/"
---

# 1240. 铺瓷砖 / Tiling a Rectangle with the Fewest Squares

## 中文题目

给定一个大小为 `n` x `m` 的长方形，返回贴满矩形所需的整数边正方形的最小数量。

**示例 1：**

![](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2019/10/25/sample_11_1592.png)

```
输入：n = 2, m = 3
输出：3
解释：需要 3 个正方形来覆盖长方形。
     2 个 1x1 的正方形
     1 个 2x2 的正方形
```

**示例 2：**

![](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2019/10/25/sample_22_1592.png)

```
输入：n = 5, m = 8
输出：5
```

**示例 3：**

![](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2019/10/25/sample_33_1592.png)

```
输入：n = 11, m = 13
输出：6
```

**提示：**

- `1 <= n, m <= 13`

## English Statement

Given a rectangle of size `n` x `m`, return *the minimum number of integer-sided squares that tile the rectangle*.

**Example 1:**

![](https://assets.leetcode.com/uploads/2019/10/17/sample_11_1592.png)

```
Input: n = 2, m = 3
Output: 3
Explanation: 3 squares are necessary to cover the rectangle.
2 (squares of 1x1)
1 (square of 2x2)
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2019/10/17/sample_22_1592.png)

```
Input: n = 5, m = 8
Output: 5
```

**Example 3:**

![](https://assets.leetcode.com/uploads/2019/10/17/sample_33_1592.png)

```
Input: n = 11, m = 13
Output: 6
```

**Constraints:**

- `1 <= n, m <= 13`

## Hints

- Can you use backtracking to solve this problem ?.
- Suppose you've placed a bunch of squares. Where is the natural spot to place the next square ?.
- The maximum number of squares to be placed will be ≤ max(n,m).

## Similar Questions

- [卖木头块](https://leetcode.cn/problems/selling-pieces-of-wood/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def tilingRectangle(self, n: int, m: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int tilingRectangle(int n, int m) {
        
    }
};
```
