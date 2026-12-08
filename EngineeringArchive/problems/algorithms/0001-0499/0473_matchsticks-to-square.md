---
id: "473"
slug: "matchsticks-to-square"
difficulty: "Medium"
category: "Algorithms"
tags: ["bit-manipulation","array","dynamic-programming","backtracking","bitmask"]
ac_rate: 47.265483707615516
likes: 591
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/matchsticks-to-square/"
leetcode_com_url: "https://leetcode.com/problems/matchsticks-to-square/"
---

# 473. 火柴拼正方形 / Matchsticks to Square

## 中文题目

你将得到一个整数数组 `matchsticks` ，其中 `matchsticks[i]` 是第 `i` 个火柴棒的长度。你要用 **所有的火柴棍** 拼成一个正方形。你 **不能折断** 任何一根火柴棒，但你可以把它们连在一起，而且每根火柴棒必须 **使用一次** 。

如果你能使这个正方形，则返回 `true` ，否则返回 `false` 。

**示例 1:**

![](https://assets.leetcode.com/uploads/2021/04/09/matchsticks1-grid.jpg)

```
输入: matchsticks = [1,1,2,2,2]
输出: true
解释: 能拼成一个边长为2的正方形，每边两根火柴。
```

**示例 2:**

```
输入: matchsticks = [3,3,3,3,4]
输出: false
解释: 不能用所有火柴拼成一个正方形。
```

**提示:**

- `1 <= matchsticks.length <= 15`
- `1 <= matchsticks[i] <= 108`

## English Statement

You are given an integer array `matchsticks` where `matchsticks[i]` is the length of the `ith` matchstick. You want to use **all the matchsticks** to make one square. You **should not break** any stick, but you can link them up, and each matchstick must be used **exactly one time**.

Return `true` if you can make this square and `false` otherwise.

**Example 1:**

![](https://assets.leetcode.com/uploads/2021/04/09/matchsticks1-grid.jpg)

```
Input: matchsticks = [1,1,2,2,2]
Output: true
Explanation: You can form a square with length 2, one side of the square came two sticks with length 1.
```

**Example 2:**

```
Input: matchsticks = [3,3,3,3,4]
Output: false
Explanation: You cannot find a way to form a square with all the matchsticks.
```

**Constraints:**

- `1 <= matchsticks.length <= 15`
- `1 <= matchsticks[i] <= 108`

## Hints

- Treat the matchsticks as an array. Can we split the array into 4 equal parts?
- Every matchstick can belong to either of the 4 sides. We don't know which one. Maybe try out all options!
- For every matchstick, we have to try out each of the 4 options i.e. which side it can belong to. We can make use of recursion for this.
- We don't really need to keep track of which matchsticks belong to a particular side during recursion. We just need to keep track of the **length** of each of the 4 sides.
- When all matchsticks have been used we simply need to see the length of all 4 sides. If they're equal, we have a square on our hands!

## Similar Questions

- [被列覆盖的最多行数](https://leetcode.cn/problems/maximum-rows-covered-by-columns/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def makesquare(self, matchsticks: list[int]) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool makesquare(vector<int>& matchsticks) {
        
    }
};
```
