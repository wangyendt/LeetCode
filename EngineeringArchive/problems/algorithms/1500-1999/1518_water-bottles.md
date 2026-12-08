---
id: "1518"
slug: "water-bottles"
difficulty: "Easy"
category: "Algorithms"
tags: ["math","simulation"]
ac_rate: 71.36823617964372
likes: 202
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/water-bottles/"
leetcode_com_url: "https://leetcode.com/problems/water-bottles/"
---

# 1518. 换水问题 / Water Bottles

## 中文题目

超市正在促销，你可以用 `numExchange` 个空水瓶从超市兑换一瓶水。最开始，你一共购入了 `numBottles` 瓶水。

如果喝掉了水瓶中的水，那么水瓶就会变成空的。

给你两个整数 `numBottles` 和 `numExchange` ，返回你 **最多** 可以喝到多少瓶水。

**示例 1：**

**![](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2020/07/19/sample_1_1875.png)**

```
输入：numBottles = 9, numExchange = 3
输出：13
解释：你可以用 3 个空瓶兑换 1 瓶水。
所以最多能喝到 9 + 3 + 1 = 13 瓶水。
```

**示例 2：**

![](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2020/07/19/sample_2_1875.png)

```
输入：numBottles = 15, numExchange = 4
输出：19
解释：你可以用 4 个空瓶兑换 1 瓶水。
所以最多能喝到 15 + 3 + 1 = 19 瓶水。
```

**提示：**

- `1 <= numBottles <= 100`
- `2 <= numExchange <= 100`

## English Statement

There are `numBottles` water bottles that are initially full of water. You can exchange `numExchange` empty water bottles from the market with one full water bottle.

The operation of drinking a full water bottle turns it into an empty bottle.

Given the two integers `numBottles` and `numExchange`, return *the **maximum** number of water bottles you can drink*.

**Example 1:**

![](https://assets.leetcode.com/uploads/2020/07/01/sample_1_1875.png)

```
Input: numBottles = 9, numExchange = 3
Output: 13
Explanation: You can exchange 3 empty bottles to get 1 full water bottle.
Number of water bottles you can drink: 9 + 3 + 1 = 13.
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2020/07/01/sample_2_1875.png)

```
Input: numBottles = 15, numExchange = 4
Output: 19
Explanation: You can exchange 4 empty bottles to get 1 full water bottle. 
Number of water bottles you can drink: 15 + 3 + 1 = 19.
```

**Constraints:**

- `1 <= numBottles <= 100`
- `2 <= numExchange <= 100`

## Hints

- Simulate the process until there are not enough empty bottles for even one full bottle of water.

## Similar Questions

- [换水问题 II](https://leetcode.cn/problems/water-bottles-ii/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def numWaterBottles(self, numBottles: int, numExchange: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int numWaterBottles(int numBottles, int numExchange) {
        
    }
};
```
