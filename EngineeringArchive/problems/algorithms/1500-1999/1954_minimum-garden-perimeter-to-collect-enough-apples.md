---
id: "1954"
slug: "minimum-garden-perimeter-to-collect-enough-apples"
difficulty: "Medium"
category: "Algorithms"
tags: ["math","binary-search"]
ac_rate: 63.578564940962764
likes: 77
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/minimum-garden-perimeter-to-collect-enough-apples/"
leetcode_com_url: "https://leetcode.com/problems/minimum-garden-perimeter-to-collect-enough-apples/"
---

# 1954. 收集足够苹果的最小花园周长 / Minimum Garden Perimeter to Collect Enough Apples

## 中文题目

给你一个用无限二维网格表示的花园，**每一个** 整数坐标处都有一棵苹果树。整数坐标 `(i, j)` 处的苹果树有 `|i| + |j|` 个苹果。

你将会买下正中心坐标是 `(0, 0)` 的一块 **正方形土地** ，且每条边都与两条坐标轴之一平行。

给你一个整数 `neededApples` ，请你返回土地的 **最小周长** ，使得 **至少** 有 `neededApples` 个苹果在土地 **里面或者边缘上**。

`|x|` 的值定义为：

- 如果 `x >= 0` ，那么值为 `x`
- 如果 `x < 0` ，那么值为 `-x`

**示例 1：**

![](https://pic.leetcode.cn/1627790803-qcBKFw-image.png)

```
输入：neededApples = 1
输出：8
解释：边长长度为 1 的正方形不包含任何苹果。
但是边长为 2 的正方形包含 12 个苹果（如上图所示）。
周长为 2 * 4 = 8 。
```

**示例 2：**

```
输入：neededApples = 13
输出：16
```

**示例 3：**

```
输入：neededApples = 1000000000
输出：5040
```

**提示：**

- `1 <= neededApples <= 1015`

## English Statement

In a garden represented as an infinite 2D grid, there is an apple tree planted at **every** integer coordinate. The apple tree planted at an integer coordinate `(i, j)` has `|i| + |j|` apples growing on it.

You will buy an axis-aligned **square plot** of land that is centered at `(0, 0)`.

Given an integer `neededApples`, return *the **minimum perimeter** of a plot such that **at least*** `neededApples` *apples are **inside or on** the perimeter of that plot*.

The value of `|x|` is defined as:

- `x` if `x >= 0`
- `-x` if `x < 0`

**Example 1:**

![](https://assets.leetcode.com/uploads/2019/08/30/1527_example_1_2.png)

```
Input: neededApples = 1
Output: 8
Explanation: A square plot of side length 1 does not contain any apples.
However, a square plot of side length 2 has 12 apples inside (as depicted in the image above).
The perimeter is 2 * 4 = 8.
```

**Example 2:**

```
Input: neededApples = 13
Output: 16
```

**Example 3:**

```
Input: neededApples = 1000000000
Output: 5040
```

**Constraints:**

- `1 <= neededApples <= 1015`

## Hints

- Find a formula for the number of apples inside a square with a side length L.
- Iterate over the possible lengths of the square until enough apples are collected.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minimumPerimeter(self, neededApples: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long minimumPerimeter(long long neededApples) {
        
    }
};
```
