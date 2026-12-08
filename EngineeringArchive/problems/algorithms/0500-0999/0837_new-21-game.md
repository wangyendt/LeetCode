---
id: "837"
slug: "new-21-game"
difficulty: "Medium"
category: "Algorithms"
tags: ["math","dynamic-programming","sliding-window","probability-and-statistics"]
ac_rate: 42.75747272984842
likes: 460
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/new-21-game/"
leetcode_com_url: "https://leetcode.com/problems/new-21-game/"
---

# 837. 新 21 点 / New 21 Game

## 中文题目

爱丽丝参与一个大致基于纸牌游戏 **“21点”** 规则的游戏，描述如下：

爱丽丝以 `0` 分开始，并在她的得分少于 `k` 分时抽取数字。 抽取时，她从 `[1, maxPts]` 的范围中随机获得一个整数作为分数进行累计，其中 `maxPts` 是一个整数。 每次抽取都是独立的，其结果具有相同的概率。

当爱丽丝获得 `k` 分 **或更多分** 时，她就停止抽取数字。

爱丽丝的分数不超过 `n` 的概率是多少？

与实际答案误差不超过 `10-5` 的答案将被视为正确答案。

**示例 1：**

```
输入：n = 10, k = 1, maxPts = 10
输出：1.00000
解释：爱丽丝得到一张牌，然后停止。
```

**示例 2：**

```
输入：n = 6, k = 1, maxPts = 10
输出：0.60000
解释：爱丽丝得到一张牌，然后停止。 在 10 种可能性中的 6 种情况下，她的得分不超过 6 分。
```

**示例 3：**

```
输入：n = 21, k = 17, maxPts = 10
输出：0.73278
```

**提示：**

- `0 <= k <= n <= 104`
- `1 <= maxPts <= 104`

## English Statement

Alice plays the following game, loosely based on the card game **"21"**.

Alice starts with `0` points and draws numbers while she has less than `k` points. During each draw, she gains an integer number of points randomly from the range `[1, maxPts]`, where `maxPts` is an integer. Each draw is independent and the outcomes have equal probabilities.

Alice stops drawing numbers when she gets `k` **or more points**.

Return the probability that Alice has `n` or fewer points.

Answers within `10-5` of the actual answer are considered accepted.

**Example 1:**

```
Input: n = 10, k = 1, maxPts = 10
Output: 1.00000
Explanation: Alice gets a single card, then stops.
```

**Example 2:**

```
Input: n = 6, k = 1, maxPts = 10
Output: 0.60000
Explanation: Alice gets a single card, then stops.
In 6 out of 10 possibilities, she is at or below 6 points.
```

**Example 3:**

```
Input: n = 21, k = 17, maxPts = 10
Output: 0.73278
```

**Constraints:**

- `0 <= k <= n <= 104`
- `1 <= maxPts <= 104`

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def new21Game(self, n: int, k: int, maxPts: int) -> float:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    double new21Game(int n, int k, int maxPts) {
        
    }
};
```
