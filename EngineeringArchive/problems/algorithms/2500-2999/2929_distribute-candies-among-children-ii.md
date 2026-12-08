---
id: "2929"
slug: "distribute-candies-among-children-ii"
difficulty: "Medium"
category: "Algorithms"
tags: ["math","combinatorics","enumeration"]
ac_rate: 52.29588546369148
likes: 51
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/distribute-candies-among-children-ii/"
leetcode_com_url: "https://leetcode.com/problems/distribute-candies-among-children-ii/"
---

# 2929. 给小朋友们分糖果 II / Distribute Candies Among Children II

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

- `1 <= n <= 106`
- `1 <= limit <= 106`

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

- `1 <= n <= 106`
- `1 <= limit <= 106`

## Hints

- We can enumerate the number of candies of one particular child, let it be `i` which means `0 <= i <= min(limit, n)`.
- Suppose the 2nd child gets `j` candies. Then `0 <= j <= limit` and `i + j <= n`.
- The 3rd child will hence get `n - i - j` candies and we should have `0 <= n - i - j <= limit`.
- After some transformations, for each `i`, we have `max(0, n - i - limit) <= j <= min(limit, n - i)`, each `j` corresponding to a solution. So the number of solutions for some `i` is `max(min(limit, n - i) - max(0, n - i - limit) + 1, 0)`. Sum the expression for every `i` in `[0, min(n, limit)]`.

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
    long long distributeCandies(int n, int limit) {
        
    }
};
```
