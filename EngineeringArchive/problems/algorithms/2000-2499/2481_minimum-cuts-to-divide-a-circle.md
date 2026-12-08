---
id: "2481"
slug: "minimum-cuts-to-divide-a-circle"
difficulty: "Easy"
category: "Algorithms"
tags: ["geometry","math"]
ac_rate: 59.383661744695864
likes: 61
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/minimum-cuts-to-divide-a-circle/"
leetcode_com_url: "https://leetcode.com/problems/minimum-cuts-to-divide-a-circle/"
---

# 2481. 分割圆的最少切割次数 / Minimum Cuts to Divide a Circle

## 中文题目

圆内一个 **有效切割** ，符合以下二者之一：

- 该切割是两个端点在圆上的线段，且该线段经过圆心。
- 该切割是一端在圆心另一端在圆上的线段。

一些有效和无效的切割如下图所示。

![](https://assets.leetcode.com/uploads/2022/10/29/alldrawio.png)

给你一个整数 `n` ，请你返回将圆切割成相等的 `n` 等分的 **最少** 切割次数。

**示例 1：**

![](https://assets.leetcode.com/uploads/2022/10/24/11drawio.png)

```
输入：n = 4
输出：2
解释：
上图展示了切割圆 2 次，得到四等分。
```

**示例 2：**

![](https://assets.leetcode.com/uploads/2022/10/24/22drawio.png)

```
输入：n = 3
输出：3
解释：
最少需要切割 3 次，将圆切成三等分。
少于 3 次切割无法将圆切成大小相等面积相同的 3 等分。
同时可以观察到，第一次切割无法将圆切割开。
```

**提示：**

- `1 <= n <= 100`

## English Statement

A **valid cut** in a circle can be:

- A cut that is represented by a straight line that touches two points on the edge of the circle and passes through its center, or
- A cut that is represented by a straight line that touches one point on the edge of the circle and its center.

Some valid and invalid cuts are shown in the figures below.

![](https://assets.leetcode.com/uploads/2022/10/29/alldrawio.png)

Given the integer `n`, return *the **minimum** number of cuts needed to divide a circle into* `n` *equal slices*.

**Example 1:**

![](https://assets.leetcode.com/uploads/2022/10/24/11drawio.png)

```
Input: n = 4
Output: 2
Explanation: 
The above figure shows how cutting the circle twice through the middle divides it into 4 equal slices.
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2022/10/24/22drawio.png)

```
Input: n = 3
Output: 3
Explanation:
At least 3 cuts are needed to divide the circle into 3 equal slices. 
It can be shown that less than 3 cuts cannot result in 3 slices of equal size and shape.
Also note that the first cut will not divide the circle into distinct parts.
```

**Constraints:**

- `1 <= n <= 100`

## Hints

- Think about odd and even values separately.
- When will we not have to cut the circle at all?

## Similar Questions

- [最小偶倍数](https://leetcode.cn/problems/smallest-even-multiple/) (Easy)
- [统计染色格子数](https://leetcode.cn/problems/count-total-number-of-colored-cells/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def numberOfCuts(self, n: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int numberOfCuts(int n) {
        
    }
};
```
