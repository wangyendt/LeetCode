---
id: "2177"
slug: "find-three-consecutive-integers-that-sum-to-a-given-number"
difficulty: "Medium"
category: "Algorithms"
tags: ["math","simulation"]
ac_rate: 71.76154672395273
likes: 21
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/find-three-consecutive-integers-that-sum-to-a-given-number/"
leetcode_com_url: "https://leetcode.com/problems/find-three-consecutive-integers-that-sum-to-a-given-number/"
---

# 2177. 找到和为给定整数的三个连续整数 / Find Three Consecutive Integers That Sum to a Given Number

## 中文题目

给你一个整数 `num` ，请你返回三个连续的整数，它们的 **和** 为 `num` 。如果 `num` 无法被表示成三个连续整数的和，请你返回一个 **空** 数组。

**示例 1：**

```
输入：num = 33
输出：[10,11,12]
解释：33 可以表示为 10 + 11 + 12 = 33 。
10, 11, 12 是 3 个连续整数，所以返回 [10, 11, 12] 。
```

**示例 2：**

```
输入：num = 4
输出：[]
解释：没有办法将 4 表示成 3 个连续整数的和。
```

**提示：**

- `0 <= num <= 1015`

## English Statement

Given an integer `num`, return *three consecutive integers (as a sorted array)* *that **sum** to* `num`. If `num` cannot be expressed as the sum of three consecutive integers, return *an **empty** array.*

**Example 1:**

```
Input: num = 33
Output: [10,11,12]
Explanation: 33 can be expressed as 10 + 11 + 12 = 33.
10, 11, 12 are 3 consecutive integers, so we return [10, 11, 12].
```

**Example 2:**

```
Input: num = 4
Output: []
Explanation: There is no way to express 4 as the sum of 3 consecutive integers.
```

**Constraints:**

- `0 <= num <= 1015`

## Hints

- Notice that if a solution exists, we can represent them as x-1, x, x+1. What does this tell us about the number?
- Notice the sum of the numbers will be 3x. Can you solve for x?

## Similar Questions

- [最长连续序列](https://leetcode.cn/problems/longest-consecutive-sequence/) (Medium)
- [买钢笔和铅笔的方案数](https://leetcode.cn/problems/number-of-ways-to-buy-pens-and-pencils/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def sumOfThree(self, num: int) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<long long> sumOfThree(long long num) {
        
    }
};
```
