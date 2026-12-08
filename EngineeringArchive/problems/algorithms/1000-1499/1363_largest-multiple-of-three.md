---
id: "1363"
slug: "largest-multiple-of-three"
difficulty: "Hard"
category: "Algorithms"
tags: ["greedy","array","math","dynamic-programming","sorting"]
ac_rate: 37.585505021855916
likes: 102
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/largest-multiple-of-three/"
leetcode_com_url: "https://leetcode.com/problems/largest-multiple-of-three/"
---

# 1363. 形成三的最大倍数 / Largest Multiple of Three

## 中文题目

给你一个整数数组 `digits`，你可以通过按 **任意顺序** 连接其中某些数字来形成 **3** 的倍数，请你返回所能得到的最大的 3 的倍数。

由于答案可能不在整数数据类型范围内，请以字符串形式返回答案。如果无法得到答案，请返回一个空字符串。返回的结果不应包含不必要的前导零。

**示例 1：**

```
输入：digits = [8,1,9]
输出："981"
```

**示例 2：**

```
输入：digits = [8,6,7,1,0]
输出："8760"
```

**示例 3：**

```
输入：digits = [1]
输出：""
```

**示例 4：**

```
输入：digits = [0,0,0,0,0,0]
输出："0"
```

**提示：**

- `1 <= digits.length <= 10^4`
- `0 <= digits[i] <= 9`

## English Statement

Given an array of digits `digits`, return *the largest multiple of **three** that can be formed by concatenating some of the given digits in **any order***. If there is no answer return an empty string.

Since the answer may not fit in an integer data type, return the answer as a string. Note that the returning answer must not contain unnecessary leading zeros.

**Example 1:**

```
Input: digits = [8,1,9]
Output: "981"
```

**Example 2:**

```
Input: digits = [8,6,7,1,0]
Output: "8760"
```

**Example 3:**

```
Input: digits = [1]
Output: ""
```

**Constraints:**

- `1 <= digits.length <= 104`
- `0 <= digits[i] <= 9`

## Hints

- A number is a multiple of three if and only if its sum of digits is a multiple of three.
- Use dynamic programming.
- To find the maximum number, try to maximize the number of digits of the number.
- Sort the digits in descending order to find the maximum number.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def largestMultipleOfThree(self, digits: list[int]) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string largestMultipleOfThree(vector<int>& digits) {
        
    }
};
```
