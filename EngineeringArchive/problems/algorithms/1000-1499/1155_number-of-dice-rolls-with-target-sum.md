---
id: "1155"
slug: "number-of-dice-rolls-with-target-sum"
difficulty: "Medium"
category: "Algorithms"
tags: ["dynamic-programming"]
ac_rate: 66.10908753451037
likes: 321
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/number-of-dice-rolls-with-target-sum/"
leetcode_com_url: "https://leetcode.com/problems/number-of-dice-rolls-with-target-sum/"
---

# 1155. 掷骰子等于目标和的方法数 / Number of Dice Rolls With Target Sum

## 中文题目

这里有 `n` 个一样的骰子，每个骰子上都有 `k` 个面，分别标号为 `1` 到 `k` 。

给定三个整数 `n`、`k` 和 `target`，请返回投掷骰子的所有可能得到的结果（共有 `kn` 种方式），使得骰子面朝上的数字总和等于 `target`。

由于答案可能很大，你需要对 `109 + 7` **取模**。

**示例 1：**

```
输入：n = 1, k = 6, target = 3
输出：1
解释：你掷了一个有 6 个面的骰子。
得到总和为 3 的结果的方式只有一种。
```

**示例 2：**

```
输入：n = 2, k = 6, target = 7
输出：6
解释：你掷了两个骰子，每个骰子有 6 个面。
有 6 种方式得到总和为 7 的结果: 1+6, 2+5, 3+4, 4+3, 5+2, 6+1。
```

**示例 3：**

```
输入：n = 30, k = 30, target = 500
输出：222616187
解释：返回的结果必须对 109 + 7 取模。
```

**提示：**

- `1 <= n, k <= 30`
- `1 <= target <= 1000`

## English Statement

You have `n` dice, and each dice has `k` faces numbered from `1` to `k`.

Given three integers `n`, `k`, and `target`, return *the number of possible ways (out of the* `kn` *total ways)* *to roll the dice, so the sum of the face-up numbers equals* `target`. Since the answer may be too large, return it **modulo** `109 + 7`.

**Example 1:**

```
Input: n = 1, k = 6, target = 3
Output: 1
Explanation: You throw one die with 6 faces.
There is only one way to get a sum of 3.
```

**Example 2:**

```
Input: n = 2, k = 6, target = 7
Output: 6
Explanation: You throw two dice, each with 6 faces.
There are 6 ways to get a sum of 7: 1+6, 2+5, 3+4, 4+3, 5+2, 6+1.
```

**Example 3:**

```
Input: n = 30, k = 30, target = 500
Output: 222616187
Explanation: The answer must be returned modulo 109 + 7.
```

**Constraints:**

- `1 <= n, k <= 30`
- `1 <= target <= 1000`

## Hints

- Use dynamic programming. The states are how many dice are remaining, and what sum total you have rolled so far.

## Similar Questions

- [通过最少操作次数使数组的和相等](https://leetcode.cn/problems/equal-sum-arrays-with-minimum-number-of-operations/) (Medium)
- [找出缺失的观测数据](https://leetcode.cn/problems/find-missing-observations/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def numRollsToTarget(self, n: int, k: int, target: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int numRollsToTarget(int n, int k, int target) {
        
    }
};
```
