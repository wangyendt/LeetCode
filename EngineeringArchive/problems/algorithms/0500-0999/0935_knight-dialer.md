---
id: "935"
slug: "knight-dialer"
difficulty: "Medium"
category: "Algorithms"
tags: ["dynamic-programming"]
ac_rate: 68.63436123348018
likes: 208
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/knight-dialer/"
leetcode_com_url: "https://leetcode.com/problems/knight-dialer/"
---

# 935. 骑士拨号器 / Knight Dialer

## 中文题目

象棋骑士有一个**独特的移动方式**，它可以垂直移动两个方格，水平移动一个方格，或者水平移动两个方格，垂直移动一个方格(两者都形成一个 **L** 的形状)。

象棋骑士可能的移动方式如下图所示:

![](https://assets.leetcode.com/uploads/2020/08/18/chess.jpg)

我们有一个象棋骑士和一个电话垫，如下所示，骑士**只能站在一个数字单元格上**(即蓝色单元格)。

![](https://assets.leetcode.com/uploads/2020/08/18/phone.jpg)

给定一个整数 n，返回我们可以拨多少个长度为 n 的不同电话号码。

你可以将骑士放置在**任何数字单元格**上，然后你应该执行 n - 1 次移动来获得长度为 n 的号码。所有的跳跃应该是**有效**的骑士跳跃。

因为答案可能很大，**所以输出答案模** `109 + 7`.

**示例 1：**

```
输入：n = 1
输出：10
解释：我们需要拨一个长度为1的数字，所以把骑士放在10个单元格中的任何一个数字单元格上都能满足条件。
```

**示例 2：**

```
输入：n = 2
输出：20
解释：我们可以拨打的所有有效号码为[04, 06, 16, 18, 27, 29, 34, 38, 40, 43, 49, 60, 61, 67, 72, 76, 81, 83, 92, 94]
```

**示例 3：**

```
输入：n = 3131
输出：136006598
解释：注意取模
```

**提示：**

- `1 <= n <= 5000`

## English Statement

The chess knight has a **unique movement**, it may move two squares vertically and one square horizontally, or two squares horizontally and one square vertically (with both forming the shape of an **L**). The possible movements of chess knight are shown in this diagram:

A chess knight can move as indicated in the chess diagram below:

![](https://assets.leetcode.com/uploads/2020/08/18/chess.jpg)

We have a chess knight and a phone pad as shown below, the knight **can only stand on a numeric cell** (i.e. blue cell).

![](https://assets.leetcode.com/uploads/2020/08/18/phone.jpg)

Given an integer `n`, return how many distinct phone numbers of length `n` we can dial.

You are allowed to place the knight **on any numeric cell** initially and then you should perform `n - 1` jumps to dial a number of length `n`. All jumps should be **valid** knight jumps.

As the answer may be very large, **return the answer modulo** `109 + 7`.

**Example 1:**

```
Input: n = 1
Output: 10
Explanation: We need to dial a number of length 1, so placing the knight over any numeric cell of the 10 cells is sufficient.
```

**Example 2:**

```
Input: n = 2
Output: 20
Explanation: All the valid number we can dial are [04, 06, 16, 18, 27, 29, 34, 38, 40, 43, 49, 60, 61, 67, 72, 76, 81, 83, 92, 94]
```

**Example 3:**

```
Input: n = 3131
Output: 136006598
Explanation: Please take care of the mod.
```

**Constraints:**

- `1 <= n <= 5000`

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def knightDialer(self, n: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int knightDialer(int n) {
        
    }
};
```
