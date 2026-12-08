---
id: "600"
slug: "non-negative-integers-without-consecutive-ones"
difficulty: "Hard"
category: "Algorithms"
tags: ["dynamic-programming"]
ac_rate: 51.98448405846446
likes: 421
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/non-negative-integers-without-consecutive-ones/"
leetcode_com_url: "https://leetcode.com/problems/non-negative-integers-without-consecutive-ones/"
---

# 600. 不含连续1的非负整数 / Non-negative Integers without Consecutive Ones

## 中文题目

给定一个正整数 `n` ，请你统计在 `[0, n]` 范围的非负整数中，有多少个整数的二进制表示中不存在 **连续的 1** 。

**示例 1:**

```
输入: n = 5
输出: 5
解释: 
下面列出范围在 [0, 5] 的非负整数与其对应的二进制表示：
0 : 0
1 : 1
2 : 10
3 : 11
4 : 100
5 : 101
其中，只有整数 3 违反规则（有两个连续的 1 ），其他 5 个满足规则。
```

**示例 2:**

```
输入: n = 1
输出: 2
```

**示例 3:**

```
输入: n = 2
输出: 3
```

**提示:**

- `1 <= n <= 109`

## English Statement

Given a positive integer `n`, return the number of the integers in the range `[0, n]` whose binary representations **do not** contain consecutive ones.

**Example 1:**

```
Input: n = 5
Output: 5
Explanation:
Here are the non-negative integers <= 5 with their corresponding binary representations:
0 : 0
1 : 1
2 : 10
3 : 11
4 : 100
5 : 101
Among them, only integer 3 disobeys the rule (two consecutive ones) and the other 5 satisfy the rule. 
```

**Example 2:**

```
Input: n = 1
Output: 2
```

**Example 3:**

```
Input: n = 2
Output: 3
```

**Constraints:**

- `1 <= n <= 109`

## Hints

_No hints available._

## Similar Questions

- [打家劫舍](https://leetcode.cn/problems/house-robber/) (Medium)
- [打家劫舍 II](https://leetcode.cn/problems/house-robber-ii/) (Medium)
- [一和零](https://leetcode.cn/problems/ones-and-zeroes/) (Medium)
- [生成不含相邻零的二进制字符串](https://leetcode.cn/problems/generate-binary-strings-without-adjacent-zeros/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def findIntegers(self, n: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int findIntegers(int n) {
        
    }
};
```
