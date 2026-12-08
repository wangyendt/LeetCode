---
id: "3100"
slug: "water-bottles-ii"
difficulty: "Medium"
category: "Algorithms"
tags: ["math","simulation"]
ac_rate: 77.40675966974418
likes: 16
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/water-bottles-ii/"
leetcode_com_url: "https://leetcode.com/problems/water-bottles-ii/"
---

# 3100. 换水问题 II / Water Bottles II

## 中文题目

给你两个整数 `numBottles` 和 `numExchange` 。

`numBottles` 代表你最初拥有的满水瓶数量。在一次操作中，你可以执行以下操作之一：

- 喝掉任意数量的满水瓶，使它们变成空水瓶。
- 用 `numExchange` 个空水瓶交换一个满水瓶。然后，将 `numExchange` 的值增加 1 。

注意，你不能使用相同的 `numExchange` 值交换多批空水瓶。例如，如果 `numBottles == 3` 并且 `numExchange == 1` ，则不能用 `3` 个空水瓶交换成 `3` 个满水瓶。

返回你 **最多** 可以喝到多少瓶水。

**示例 1：**

![](https://assets.leetcode.com/uploads/2024/01/28/exampleone1.png)

```
输入：numBottles = 13, numExchange = 6
输出：15
解释：上表显示了满水瓶的数量、空水瓶的数量、numExchange 的值，以及累计喝掉的水瓶数量。
```

**示例 2：**

![](https://assets.leetcode.com/uploads/2024/01/28/example231.png)

```
输入：numBottles = 10, numExchange = 3
输出：13
解释：上表显示了满水瓶的数量、空水瓶的数量、numExchange 的值，以及累计喝掉的水瓶数量。
```

**提示：**

- ` 1 <= numBottles <= 100  `
- `1 <= numExchange <= 100`

## English Statement

You are given two integers `numBottles` and `numExchange`.

`numBottles` represents the number of full water bottles that you initially have. In one operation, you can perform one of the following operations:

- Drink any number of full water bottles turning them into empty bottles.
- Exchange `numExchange` empty bottles with one full water bottle. Then, increase `numExchange` by one.

Note that you cannot exchange multiple batches of empty bottles for the same value of `numExchange`. For example, if `numBottles == 3` and `numExchange == 1`, you cannot exchange `3` empty water bottles for `3` full bottles.

Return *the **maximum** number of water bottles you can drink*.

**Example 1:**

![](https://assets.leetcode.com/uploads/2024/01/28/exampleone1.png)

```
Input: numBottles = 13, numExchange = 6
Output: 15
Explanation: The table above shows the number of full water bottles, empty water bottles, the value of numExchange, and the number of bottles drunk.
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2024/01/28/example231.png)

```
Input: numBottles = 10, numExchange = 3
Output: 13
Explanation: The table above shows the number of full water bottles, empty water bottles, the value of numExchange, and the number of bottles drunk.
```

**Constraints:**

- ` 1 <= numBottles <= 100  `
- `1 <= numExchange <= 100`

## Hints

- Simulate the process step by step. At each step, drink `numExchange` bottles of water then exchange them for a full bottle. Keep repeating this step until you cannot exchange bottles anymore.

## Similar Questions

- [换水问题](https://leetcode.cn/problems/water-bottles/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def maxBottlesDrunk(self, numBottles: int, numExchange: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maxBottlesDrunk(int numBottles, int numExchange) {
        
    }
};
```
