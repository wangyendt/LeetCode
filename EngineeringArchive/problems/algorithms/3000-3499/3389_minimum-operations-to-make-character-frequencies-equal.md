---
id: "3389"
slug: "minimum-operations-to-make-character-frequencies-equal"
difficulty: "Hard"
category: "Algorithms"
tags: ["hash-table","string","dynamic-programming","counting","enumeration"]
ac_rate: 37.40581270182992
likes: 14
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-operations-to-make-character-frequencies-equal/"
leetcode_com_url: "https://leetcode.com/problems/minimum-operations-to-make-character-frequencies-equal/"
---

# 3389. 使字符频率相等的最少操作次数 / Minimum Operations to Make Character Frequencies Equal

## 中文题目

给你一个字符串 `s` 。

如果字符串 `t` 中的字符出现次数相等，那么我们称 `t` 为 **好的** 。

你可以执行以下操作 **任意次** ：

- 从 `s` 中删除一个字符。
- 往 `s` 中添加一个字符。
- 将 `s` 中一个字母变成字母表中下一个字母。

**注意** ，第三个操作不能将 `'z'` 变为 `'a'` 。

请你返回将 `s` 变 **好** 的 **最少** 操作次数。

**示例 1：**

**输入：**s = "acab"

**输出：**1

**解释：**

删掉一个字符 `'a'` ，`s` 变为好的。

**示例 2：**

**输入：**s = "wddw"

**输出：**0

**解释：**

`s` 一开始就是好的，所以不需要执行任何操作。

**示例 3：**

**输入：**s = "aaabc"

**输出：**2

**解释：**

通过以下操作，将 `s` 变好：

- 将一个 `'a'` 变为 `'b'` 。
- 往 `s` 中插入一个 `'c'` 。

**提示：**

- `1 <= s.length <= 2 * 104`
- `s` 只包含小写英文字母。

## English Statement

You are given a string `s`.

A string `t` is called **good** if all characters of `t` occur the same number of times.

You can perform the following operations **any number of times**:

- Delete a character from `s`.
- Insert a character in `s`.
- Change a character in `s` to its next letter in the alphabet.

**Note** that you cannot change `'z'` to `'a'` using the third operation.

Return the **minimum** number of operations required to make `s` **good**.

**Example 1:**

**Input:** s = "acab"

**Output:** 1

**Explanation:**

We can make `s` good by deleting one occurrence of character `'a'`.

**Example 2:**

**Input:** s = "wddw"

**Output:** 0

**Explanation:**

We do not need to perform any operations since `s` is initially good.

**Example 3:**

**Input:** s = "aaabc"

**Output:** 2

**Explanation:**

We can make `s` good by applying these operations:

- Change one occurrence of `'a'` to `'b'`
- Insert one occurrence of `'c'` into `s`

**Constraints:**

- `3 <= s.length <= 2 * 104`
- `s` contains only lowercase English letters.

## Hints

- The order of the letters in the string is irrelevant.
- Compute an occurrence array `occ` where `occ[x]` is the number of occurrences of the `x` character of the alphabet. How do the described operations change `occ`?
- We have three types of operations: increase any `occ[x]` by 1, decrease any `occ[x]` by 1, or decrease any `occ[x]` by 1 and simultaneously increase `occ[x + 1]` by 1 at the same time. To make `s` good, we need to make `occ` good. `occ` is good if and only if every `occ[x]` equals either 0 or some constant `c`.
- If you know the value of `c`, how can you calculate the minimum operations required to make `occ` good?
- Observation 1: It is never optimal to apply the third type of operation (simultaneous decrease and increase) on two continuous elements `occ[x]` and `occ[x + 1]`. Instead, we can decrease `occ[x]` by 1 then increase `occ[x + 2]` by 1 to achieve the same effect.
- Observation 2: It is never optimal to increase an element of `occ` then decrease it, or vice versa.
- Use dynamic programming where `dp[i]` is the minimum number of operations required to make `occ[0..i]` good. You will need to use the above observations to come up with the transitions.

## Similar Questions

- [制造字母异位词的最小步骤数](https://leetcode.cn/problems/minimum-number-of-steps-to-make-two-strings-anagram/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def makeStringGood(self, s: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int makeStringGood(string s) {
        
    }
};
```
