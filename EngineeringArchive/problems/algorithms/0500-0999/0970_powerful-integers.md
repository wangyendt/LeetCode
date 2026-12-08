---
id: "970"
slug: "powerful-integers"
difficulty: "Medium"
category: "Algorithms"
tags: ["hash-table","math","enumeration"]
ac_rate: 47.01202563957116
likes: 124
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/powerful-integers/"
leetcode_com_url: "https://leetcode.com/problems/powerful-integers/"
---

# 970. 强整数 / Powerful Integers

## 中文题目

给定三个整数 `x` 、 `y` 和 `bound` ，返回 *值小于或等于 `bound` 的所有 **强整数** 组成的列表* 。

如果某一整数可以表示为 `xi + yj` ，其中整数 `i >= 0` 且 `j >= 0`，那么我们认为该整数是一个 **强整数** 。

你可以按 **任何顺序** 返回答案。在你的回答中，每个值 **最多** 出现一次。

**示例 1：**

```
输入：x = 2, y = 3, bound = 10
输出：[2,3,4,5,7,9,10]
解释： 
2 = 20 + 30
3 = 21 + 30
4 = 20 + 31
5 = 21 + 31
7 = 22 + 31
9 = 23 + 30
10 = 20 + 32
```

**示例 2：**

```
输入：x = 3, y = 5, bound = 15
输出：[2,4,6,8,10,14]
```

**提示：**

- `1 <= x, y <= 100`
- `0 <= bound <= 106`

## English Statement

Given three integers `x`, `y`, and `bound`, return *a list of all the **powerful integers** that have a value less than or equal to* `bound`.

An integer is **powerful** if it can be represented as `xi + yj` for some integers `i >= 0` and `j >= 0`.

You may return the answer in **any order**. In your answer, each value should occur **at most once**.

**Example 1:**

```
Input: x = 2, y = 3, bound = 10
Output: [2,3,4,5,7,9,10]
Explanation:
2 = 20 + 30
3 = 21 + 30
4 = 20 + 31
5 = 21 + 31
7 = 22 + 31
9 = 23 + 30
10 = 20 + 32
```

**Example 2:**

```
Input: x = 3, y = 5, bound = 15
Output: [2,4,6,8,10,14]
```

**Constraints:**

- `1 <= x, y <= 100`
- `0 <= bound <= 106`

## Hints

_No hints available._

## Similar Questions

- [统计强大整数的数目](https://leetcode.cn/problems/count-the-number-of-powerful-integers/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def powerfulIntegers(self, x: int, y: int, bound: int) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> powerfulIntegers(int x, int y, int bound) {
        
    }
};
```
