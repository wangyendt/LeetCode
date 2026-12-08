---
id: "2840"
slug: "check-if-strings-can-be-made-equal-with-operations-ii"
difficulty: "Medium"
category: "Algorithms"
tags: ["hash-table","string","sorting"]
ac_rate: 74.31104929148918
likes: 24
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/check-if-strings-can-be-made-equal-with-operations-ii/"
leetcode_com_url: "https://leetcode.com/problems/check-if-strings-can-be-made-equal-with-operations-ii/"
---

# 2840. 判断通过操作能否让字符串相等 II / Check if Strings Can be Made Equal With Operations II

## 中文题目

给你两个字符串 `s1` 和 `s2` ，两个字符串长度都为 `n` ，且只包含 **小写** 英文字母。

你可以对两个字符串中的 **任意一个** 执行以下操作 **任意** 次：

- 选择两个下标 `i` 和 `j` ，满足 `i < j` 且 `j - i` 是 **偶数**，然后 **交换** 这个字符串中两个下标对应的字符。

如果你可以让字符串 `s1` 和 `s2` 相等，那么返回 `true` ，否则返回 `false` 。

**示例 1：**

```
输入：s1 = "abcdba", s2 = "cabdab"
输出：true
解释：我们可以对 s1 执行以下操作：
- 选择下标 i = 0 ，j = 2 ，得到字符串 s1 = "cbadba" 。
- 选择下标 i = 2 ，j = 4 ，得到字符串 s1 = "cbbdaa" 。
- 选择下标 i = 1 ，j = 5 ，得到字符串 s1 = "cabdab" = s2 。
```

**示例 2：**

```
输入：s1 = "abe", s2 = "bea"
输出：false
解释：无法让两个字符串相等。
```

**提示：**

- `n == s1.length == s2.length`
- `1 <= n <= 105`
- `s1` 和 `s2` 只包含小写英文字母。

## English Statement

You are given two strings `s1` and `s2`, both of length `n`, consisting of **lowercase** English letters.

You can apply the following operation on **any** of the two strings **any** number of times:

- Choose any two indices `i` and `j` such that `i < j` and the difference `j - i` is **even**, then **swap** the two characters at those indices in the string.

Return `true` *if you can make the strings* `s1` *and* `s2` *equal, and* `false` *otherwise*.

**Example 1:**

```
Input: s1 = "abcdba", s2 = "cabdab"
Output: true
Explanation: We can apply the following operations on s1:
- Choose the indices i = 0, j = 2. The resulting string is s1 = "cbadba".
- Choose the indices i = 2, j = 4. The resulting string is s1 = "cbbdaa".
- Choose the indices i = 1, j = 5. The resulting string is s1 = "cabdab" = s2.
```

**Example 2:**

```
Input: s1 = "abe", s2 = "bea"
Output: false
Explanation: It is not possible to make the two strings equal.
```

**Constraints:**

- `n == s1.length == s2.length`
- `1 <= n <= 105`
- `s1` and `s2` consist only of lowercase English letters.

## Hints

- Characters in two positions can be swapped if and only if the two positions have the same parity.
- To be able to make the two strings equal, the characters at even and odd positions in the strings should be the same.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def checkStrings(self, s1: str, s2: str) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool checkStrings(string s1, string s2) {
        
    }
};
```
