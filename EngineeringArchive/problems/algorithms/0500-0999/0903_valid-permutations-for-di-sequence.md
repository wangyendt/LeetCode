---
id: "903"
slug: "valid-permutations-for-di-sequence"
difficulty: "Hard"
category: "Algorithms"
tags: ["string","dynamic-programming","prefix-sum"]
ac_rate: 60.6653777992589
likes: 164
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/valid-permutations-for-di-sequence/"
leetcode_com_url: "https://leetcode.com/problems/valid-permutations-for-di-sequence/"
---

# 903. DI 序列的有效排列 / Valid Permutations for DI Sequence

## 中文题目

给定一个长度为 `n` 的字符串 `s` ，其中 `s[i]` 是:

- `“D”` 意味着减少，或者
- `“I”` 意味着增加

**有效排列** 是对有 `n + 1` 个在 `[0, n]` 范围内的整数的一个排列 `perm` ，使得对所有的 `i`：

- 如果 `s[i] == 'D'`，那么 `perm[i] > perm[i+1]`，以及；
- 如果 `s[i] == 'I'`，那么 `perm[i] < perm[i+1]`。

返回 ***有效排列***  `perm`*的数量* 。因为答案可能很大，所以请**返回你的答案对** `109 + 7` **取余**。

**示例 1：**

```
输入：s = "DID"
输出：5
解释：
(0, 1, 2, 3) 的五个有效排列是：
(1, 0, 3, 2)
(2, 0, 3, 1)
(2, 1, 3, 0)
(3, 0, 2, 1)
(3, 1, 2, 0)
```

**示例 2:**

```
输入: s = "D"
输出: 1
```

**提示:**

- `n == s.length`
- `1 <= n <= 200`
- `s[i]` 不是 `'I'` 就是 `'D'`

## English Statement

You are given a string `s` of length `n` where `s[i]` is either:

- `'D'` means decreasing, or
- `'I'` means increasing.

A permutation `perm` of `n + 1` integers of all the integers in the range `[0, n]` is called a **valid permutation** if for all valid `i`:

- If `s[i] == 'D'`, then `perm[i] > perm[i + 1]`, and
- If `s[i] == 'I'`, then `perm[i] < perm[i + 1]`.

Return *the number of **valid permutations*** `perm`. Since the answer may be large, return it **modulo** `109 + 7`.

**Example 1:**

```
Input: s = "DID"
Output: 5
Explanation: The 5 valid permutations of (0, 1, 2, 3) are:
(1, 0, 3, 2)
(2, 0, 3, 1)
(2, 1, 3, 0)
(3, 0, 2, 1)
(3, 1, 2, 0)
```

**Example 2:**

```
Input: s = "D"
Output: 1
```

**Constraints:**

- `n == s.length`
- `1 <= n <= 200`
- `s[i]` is either `'I'` or `'D'`.

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def numPermsDISequence(self, s: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int numPermsDISequence(string s) {
        
    }
};
```
