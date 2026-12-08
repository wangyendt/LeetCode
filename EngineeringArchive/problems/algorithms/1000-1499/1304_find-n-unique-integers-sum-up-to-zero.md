---
id: "1304"
slug: "find-n-unique-integers-sum-up-to-zero"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","math"]
ac_rate: 72.5906239107703
likes: 112
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/find-n-unique-integers-sum-up-to-zero/"
leetcode_com_url: "https://leetcode.com/problems/find-n-unique-integers-sum-up-to-zero/"
---

# 1304. 和为零的 N 个不同整数 / Find N Unique Integers Sum up to Zero

## 中文题目

给你一个整数 `n`，请你返回 **任意** 一个由 `n` 个 **各不相同** 的整数组成的数组，并且这 `n` 个数相加和为 `0` 。

**示例 1：**

```
输入：n = 5
输出：[-7,-1,1,3,4]
解释：这些数组也是正确的 [-5,-1,1,2,3]，[-3,-1,2,-2,4]。
```

**示例 2：**

```
输入：n = 3
输出：[-1,0,1]
```

**示例 3：**

```
输入：n = 1
输出：[0]
```

**提示：**

- `1 <= n <= 1000`

## English Statement

Given an integer `n`, return **any** array containing `n` **unique** integers such that they add up to `0`.

**Example 1:**

```
Input: n = 5
Output: [-7,-1,1,3,4]
Explanation: These arrays also are accepted [-5,-1,1,2,3] , [-3,-1,2,-2,4].
```

**Example 2:**

```
Input: n = 3
Output: [-1,0,1]
```

**Example 3:**

```
Input: n = 1
Output: [0]
```

**Constraints:**

- `1 <= n <= 1000`

## Hints

- Return an array where the values are symmetric. (+x , -x).
- If n is odd, append value 0 in your returned array.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def sumZero(self, n: int) -> list[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> sumZero(int n) {
        
    }
};
```
