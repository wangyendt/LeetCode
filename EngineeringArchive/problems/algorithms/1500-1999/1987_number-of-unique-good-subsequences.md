---
id: "1987"
slug: "number-of-unique-good-subsequences"
difficulty: "Hard"
category: "Algorithms"
tags: ["string","dynamic-programming"]
ac_rate: 53.896103896103895
likes: 67
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/number-of-unique-good-subsequences/"
leetcode_com_url: "https://leetcode.com/problems/number-of-unique-good-subsequences/"
---

# 1987. 不同的好子序列数目 / Number of Unique Good Subsequences

## 中文题目

给你一个二进制字符串 `binary` 。 `binary` 的一个 **子序列** 如果是 **非空** 的且没有 **前导** **0** （除非数字是 `"0"` 本身），那么它就是一个 **好** 的子序列。

请你找到 `binary` **不同好子序列** 的数目。

- 比方说，如果 `binary = "001"` ，那么所有 **好** 子序列为 `["0", "0", "1"]` ，所以 **不同** 的好子序列为 `"0"` 和 `"1"` 。 注意，子序列 `"00"` ，`"01"` 和 `"001"` 不是好的，因为它们有前导 0 。

请你返回 `binary` 中 **不同好子序列** 的数目。由于答案可能很大，请将它对 `109 + 7` **取余** 后返回。

一个 **子序列** 指的是从原数组中删除若干个（可以一个也不删除）元素后，不改变剩余元素顺序得到的序列。

**示例 1：**

```
输入：binary = "001"
输出：2
解释：好的二进制子序列为 ["0", "0", "1"] 。
不同的好子序列为 "0" 和 "1" 。
```

**示例 2：**

```
输入：binary = "11"
输出：2
解释：好的二进制子序列为 ["1", "1", "11"] 。
不同的好子序列为 "1" 和 "11" 。
```

**示例 3：**

```
输入：binary = "101"
输出：5
解释：好的二进制子序列为 ["1", "0", "1", "10", "11", "101"] 。
不同的好子序列为 "0" ，"1" ，"10" ，"11" 和 "101" 。
```

**提示：**

- `1 <= binary.length <= 105`
- `binary` 只含有 `'0'` 和 `'1'` 。

## English Statement

You are given a binary string `binary`. A **subsequence** of `binary` is considered **good** if it is **not empty** and has **no leading zeros** (with the exception of `"0"`).

Find the number of **unique good subsequences** of `binary`.

- For example, if `binary = "001"`, then all the **good** subsequences are `["0", "0", "1"]`, so the **unique** good subsequences are `"0"` and `"1"`. Note that subsequences `"00"`, `"01"`, and `"001"` are not good because they have leading zeros.

Return *the number of **unique good subsequences** of* `binary`. Since the answer may be very large, return it **modulo** `109 + 7`.

A **subsequence** is a sequence that can be derived from another sequence by deleting some or no elements without changing the order of the remaining elements.

**Example 1:**

```
Input: binary = "001"
Output: 2
Explanation: The good subsequences of binary are ["0", "0", "1"].
The unique good subsequences are "0" and "1".
```

**Example 2:**

```
Input: binary = "11"
Output: 2
Explanation: The good subsequences of binary are ["1", "1", "11"].
The unique good subsequences are "1" and "11".
```

**Example 3:**

```
Input: binary = "101"
Output: 5
Explanation: The good subsequences of binary are ["1", "0", "1", "10", "11", "101"]. 
The unique good subsequences are "0", "1", "10", "11", and "101".
```

**Constraints:**

- `1 <= binary.length <= 105`
- `binary` consists of only `'0'`s and `'1'`s.

## Hints

- The number of unique good subsequences is equal to the number of unique decimal values there are for all possible subsequences.
- Find the answer at each index based on the previous indexes' answers.

## Similar Questions

- [不同的子序列](https://leetcode.cn/problems/distinct-subsequences/) (Hard)
- [不同的子序列 II](https://leetcode.cn/problems/distinct-subsequences-ii/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def numberOfUniqueGoodSubsequences(self, binary: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int numberOfUniqueGoodSubsequences(string binary) {
        
    }
};
```
