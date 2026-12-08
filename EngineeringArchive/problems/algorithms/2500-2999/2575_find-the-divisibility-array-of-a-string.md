---
id: "2575"
slug: "find-the-divisibility-array-of-a-string"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","math","string"]
ac_rate: 43.57299059527483
likes: 61
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/find-the-divisibility-array-of-a-string/"
leetcode_com_url: "https://leetcode.com/problems/find-the-divisibility-array-of-a-string/"
---

# 2575. 找出字符串的可整除数组 / Find the Divisibility Array of a String

## 中文题目

给你一个下标从 **0** 开始的字符串 `word` ，长度为 `n` ，由从 `0` 到 `9` 的数字组成。另给你一个正整数 `m` 。

`word` 的 **可整除数组** `div` 是一个长度为 `n` 的整数数组，并满足：

- 如果 `word[0,...,i]` 所表示的 **数值** 能被 `m` 整除，`div[i] = 1`
- 否则，`div[i] = 0`

返回 `word` 的可整除数组。

**示例 1：**

```
输入：word = "998244353", m = 3
输出：[1,1,0,0,0,1,1,0,0]
解释：仅有 4 个前缀可以被 3 整除："9"、"99"、"998244" 和 "9982443" 。
```

**示例 2：**

```
输入：word = "1010", m = 10
输出：[0,1,0,1]
解释：仅有 2 个前缀可以被 10 整除："10" 和 "1010" 。
```

**提示：**

- `1 <= n <= 105`
- `word.length == n`
- `word` 由数字 `0` 到 `9` 组成
- `1 <= m <= 109`

## English Statement

You are given a **0-indexed** string `word` of length `n` consisting of digits, and a positive integer `m`.

The **divisibility array** `div` of `word` is an integer array of length `n` such that:

- `div[i] = 1` if the **numeric value** of `word[0,...,i]` is divisible by `m`, or
- `div[i] = 0` otherwise.

Return *the divisibility array of* `word`.

**Example 1:**

```
Input: word = "998244353", m = 3
Output: [1,1,0,0,0,1,1,0,0]
Explanation: There are only 4 prefixes that are divisible by 3: "9", "99", "998244", and "9982443".
```

**Example 2:**

```
Input: word = "1010", m = 10
Output: [0,1,0,1]
Explanation: There are only 2 prefixes that are divisible by 10: "10", and "1010".
```

**Constraints:**

- `1 <= n <= 105`
- `word.length == n`
- `word` consists of digits from `0` to `9`
- `1 <= m <= 109`

## Hints

- We can check if the numeric value of the prefix of the given string is divisible by m by computing the remainder of the numeric value of the prefix when divided by m.
- The remainder of the numeric value of a prefix ending at index i can be computed from the remainder of the prefix ending at index i-1.

## Similar Questions

- [和可被 K 整除的子数组](https://leetcode.cn/problems/subarray-sums-divisible-by-k/) (Medium)
- [使数组和能被 P 整除](https://leetcode.cn/problems/make-sum-divisible-by-p/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def divisibilityArray(self, word: str, m: int) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> divisibilityArray(string word, int m) {
        
    }
};
```
