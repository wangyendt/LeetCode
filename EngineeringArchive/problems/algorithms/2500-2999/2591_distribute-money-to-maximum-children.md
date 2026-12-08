---
id: "2591"
slug: "distribute-money-to-maximum-children"
difficulty: "Easy"
category: "Algorithms"
tags: ["greedy","math"]
ac_rate: 26.81949578789922
likes: 132
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/distribute-money-to-maximum-children/"
leetcode_com_url: "https://leetcode.com/problems/distribute-money-to-maximum-children/"
---

# 2591. 将钱分给最多的儿童 / Distribute Money to Maximum Children

## 中文题目

给你一个整数 `money` ，表示你总共有的钱数（单位为美元）和另一个整数 `children` ，表示你要将钱分配给多少个儿童。

你需要按照如下规则分配：

- 所有的钱都必须被分配。
- 每个儿童至少获得 `1` 美元。
- 没有人获得 `4` 美元。

请你按照上述规则分配金钱，并返回 **最多** 有多少个儿童获得 **恰好** `8` 美元。如果没有任何分配方案，返回 `-1` 。

**示例 1：**

```
输入：money = 20, children = 3
输出：1
解释：
最多获得 8 美元的儿童数为 1 。一种分配方案为：
- 给第一个儿童分配 8 美元。
- 给第二个儿童分配 9 美元。
- 给第三个儿童分配 3 美元。
没有分配方案能让获得 8 美元的儿童数超过 1 。
```

**示例 2：**

```
输入：money = 16, children = 2
输出：2
解释：每个儿童都可以获得 8 美元。
```

**提示：**

- `1 <= money <= 200`
- `2 <= children <= 30`

## English Statement

You are given an integer `money` denoting the amount of money (in dollars) that you have and another integer `children` denoting the number of children that you must distribute the money to.

You have to distribute the money according to the following rules:

- All money must be distributed.
- Everyone must receive at least `1` dollar.
- Nobody receives `4` dollars.

Return *the **maximum** number of children who may receive **exactly*** `8` *dollars if you distribute the money according to the aforementioned rules*. If there is no way to distribute the money, return `-1`.

**Example 1:**

```
Input: money = 20, children = 3
Output: 1
Explanation: 
The maximum number of children with 8 dollars will be 1. One of the ways to distribute the money is:
- 8 dollars to the first child.
- 9 dollars to the second child. 
- 3 dollars to the third child.
It can be proven that no distribution exists such that number of children getting 8 dollars is greater than 1.
```

**Example 2:**

```
Input: money = 16, children = 2
Output: 2
Explanation: Each child can be given 8 dollars.
```

**Constraints:**

- `1 <= money <= 200`
- `2 <= children <= 30`

## Hints

- Can we distribute the money according to the rules if we give 'k' children exactly 8 dollars?
- Brute force to find the largest possible value of k, or return -1 if there doesn’t exist any such k.

## Similar Questions

- [分糖果 II](https://leetcode.cn/problems/distribute-candies-to-people/) (Easy)
- [公平分发饼干](https://leetcode.cn/problems/fair-distribution-of-cookies/) (Medium)
- [计算力扣银行的钱](https://leetcode.cn/problems/calculate-money-in-leetcode-bank/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def distMoney(self, money: int, children: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int distMoney(int money, int children) {
        
    }
};
```
