---
id: "2928"
slug: "distribute-candies-among-children-i"
difficulty: "Easy"
category: "Algorithms"
tags: ["math","combinatorics","enumeration"]
ac_rate: 81.85063236606456
likes: 67
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/distribute-candies-among-children-i/"
leetcode_com_url: "https://leetcode.com/problems/distribute-candies-among-children-i/"
---

# 2928. 给小朋友们分糖果 I / Distribute Candies Among Children I

## 中文题目

给你两个正整数 `n` 和 `limit` 。

请你将 `n` 颗糖果分给 `3` 位小朋友，确保没有任何小朋友得到超过 `limit` 颗糖果，请你返回满足此条件下的 **总方案数** 。

**示例 1：**

```
输入：n = 5, limit = 2
输出：3
解释：总共有 3 种方法分配 5 颗糖果，且每位小朋友的糖果数不超过 2 ：(1, 2, 2) ，(2, 1, 2) 和 (2, 2, 1) 。
```

**示例 2：**

```
输入：n = 3, limit = 3
输出：10
解释：总共有 10 种方法分配 3 颗糖果，且每位小朋友的糖果数不超过 3 ：(0, 0, 3) ，(0, 1, 2) ，(0, 2, 1) ，(0, 3, 0) ，(1, 0, 2) ，(1, 1, 1) ，(1, 2, 0) ，(2, 0, 1) ，(2, 1, 0) 和 (3, 0, 0) 。
```

**提示：**

- `1 <= n <= 50`
- `1 <= limit <= 50`

## English Statement

You are given two positive integers `n` and `limit`.

Return *the **total number** of ways to distribute* `n` *candies among* `3` *children such that no child gets more than* `limit` *candies.*

**Example 1:**

```
Input: n = 5, limit = 2
Output: 3
Explanation: There are 3 ways to distribute 5 candies such that no child gets more than 2 candies: (1, 2, 2), (2, 1, 2) and (2, 2, 1).
```

**Example 2:**

```
Input: n = 3, limit = 3
Output: 10
Explanation: There are 10 ways to distribute 3 candies such that no child gets more than 3 candies: (0, 0, 3), (0, 1, 2), (0, 2, 1), (0, 3, 0), (1, 0, 2), (1, 1, 1), (1, 2, 0), (2, 0, 1), (2, 1, 0) and (3, 0, 0).
```

**Constraints:**

- `1 <= n <= 50`
- `1 <= limit <= 50`

## Hints

- Use three nested for loops to check all the triplets.

## Similar Questions

- [计算分配糖果的不同方式](https://leetcode.cn/problems/count-ways-to-distribute-candies/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def distributeCandies(self, n: int, limit: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int distributeCandies(int n, int limit) {
        
    }
};
```
