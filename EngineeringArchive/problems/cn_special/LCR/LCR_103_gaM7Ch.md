---
id: "LCR 103"
slug: "gaM7Ch"
difficulty: "Medium"
category: "Algorithms"
tags: ["breadth-first-search","array","dynamic-programming"]
ac_rate: 53.81621975147155
likes: 114
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/gaM7Ch/"
leetcode_com_url: "https://leetcode.com/problems/gaM7Ch/"
---

# LCR 103. 零钱兑换

## 中文题目

给定不同面额的硬币 `coins` 和一个总金额 `amount`。编写一个函数来计算可以凑成总金额所需的最少的硬币个数。如果没有任何一种硬币组合能组成总金额，返回 `-1`。

你可以认为每种硬币的数量是无限的。

**示例 1：**

```
输入：coins = [1, 2, 5], amount = 11
输出：3 
解释：11 = 5 + 5 + 1
```

**示例 2：**

```
输入：coins = [2], amount = 3
输出：-1
```

**示例 3：**

```
输入：coins = [1], amount = 0
输出：0
```

**示例 4：**

```
输入：coins = [1], amount = 1
输出：1
```

**示例 5：**

```
输入：coins = [1], amount = 2
输出：2
```

**提示：**

- `1 <= coins.length <= 12`
- `1 <= coins[i] <= 231 - 1`
- `0 <= amount <= 104`

注意：本题与主站 322 题相同： [https://leetcode.cn/problems/coin-change/](https://leetcode.cn/problems/coin-change/)

## English Statement

English description is not available for the problem. Please switch to Chinese.

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
```

## C++ Starter Code

```cpp
class Solution {
public:
    int coinChange(vector<int>& coins, int amount) {

    }
};
```
