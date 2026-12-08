---
id: "1061"
slug: "lexicographically-smallest-equivalent-string"
difficulty: "Medium"
category: "Algorithms"
tags: ["union-find","string"]
ac_rate: 74.27333752190735
likes: 87
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/lexicographically-smallest-equivalent-string/"
leetcode_com_url: "https://leetcode.com/problems/lexicographically-smallest-equivalent-string/"
---

# 1061. 按字典序排列最小的等效字符串 / Lexicographically Smallest Equivalent String

## 中文题目

给出长度相同的两个字符串`s1` 和 `s2` ，还有一个字符串 `baseStr` 。

其中 `s1[i]` 和 `s2[i]` 是一组等价字符。

- 举个例子，如果 `s1 = "abc"` 且 `s2 = "cde"`，那么就有 `'a' == 'c', 'b' == 'd', 'c' == 'e'`。

等价字符遵循任何等价关系的一般规则：

- **自反性** ：`'a' == 'a'`
- **对称性** ：`'a' == 'b'` 则必定有 `'b' == 'a'`
- **传递性** ：`'a' == 'b'` 且 `'b' == 'c'` 就表明 `'a' == 'c'`

例如， `s1 = "abc"` 和 `s2 = "cde"` 的等价信息和之前的例子一样，那么 `baseStr = "eed"` , `"acd"` 或 `"aab"`，这三个字符串都是等价的，而 `"aab"` 是 `baseStr` 的按字典序最小的等价字符串

利用 `s1` 和 `s2` 的等价信息，找出并返回 `baseStr` 的按字典序排列最小的等价字符串。

**示例 1：**

```
输入：s1 = "parker", s2 = "morris", baseStr = "parser"
输出："makkek"
解释：根据 A 和 B 中的等价信息，我们可以将这些字符分为 [m,p], [a,o], [k,r,s], [e,i] 共 4 组。每组中的字符都是等价的，并按字典序排列。所以答案是 "makkek"。
```

**示例 2：**

```
输入：s1 = "hello", s2 = "world", baseStr = "hold"
输出："hdld"
解释：根据 A 和 B 中的等价信息，我们可以将这些字符分为 [h,w], [d,e,o], [l,r] 共 3 组。所以只有 S 中的第二个字符 'o' 变成 'd'，最后答案为 "hdld"。
```

**示例 3：**

```
输入：s1 = "leetcode", s2 = "programs", baseStr = "sourcecode"
输出："aauaaaaada"
解释：我们可以把 A 和 B 中的等价字符分为 [a,o,e,r,s,c], [l,p], [g,t] 和 [d,m] 共 4 组，因此 S 中除了 'u' 和 'd' 之外的所有字母都转化成了 'a'，最后答案为 "aauaaaaada"。
```

**提示：**

- `1 <= s1.length, s2.length, baseStr <= 1000`
- `s1.length == s2.length`
- 字符串`s1`, `s2`, and `baseStr` 仅由从 `'a'` 到 `'z'` 的小写英文字母组成。

## English Statement

You are given two strings of the same length `s1` and `s2` and a string `baseStr`.

We say `s1[i]` and `s2[i]` are equivalent characters.

- For example, if `s1 = "abc"` and `s2 = "cde"`, then we have `'a' == 'c'`, `'b' == 'd'`, and `'c' == 'e'`.

Equivalent characters follow the usual rules of any equivalence relation:

- **Reflexivity:** `'a' == 'a'`.
- **Symmetry:** `'a' == 'b'` implies `'b' == 'a'`.
- **Transitivity:** `'a' == 'b'` and `'b' == 'c'` implies `'a' == 'c'`.

For example, given the equivalency information from `s1 = "abc"` and `s2 = "cde"`, `"acd"` and `"aab"` are equivalent strings of `baseStr = "eed"`, and `"aab"` is the lexicographically smallest equivalent string of `baseStr`.

Return *the lexicographically smallest equivalent string of* `baseStr` *by using the equivalency information from* `s1` *and* `s2`.

**Example 1:**

```
Input: s1 = "parker", s2 = "morris", baseStr = "parser"
Output: "makkek"
Explanation: Based on the equivalency information in s1 and s2, we can group their characters as [m,p], [a,o], [k,r,s], [e,i].
The characters in each group are equivalent and sorted in lexicographical order.
So the answer is "makkek".
```

**Example 2:**

```
Input: s1 = "hello", s2 = "world", baseStr = "hold"
Output: "hdld"
Explanation: Based on the equivalency information in s1 and s2, we can group their characters as [h,w], [d,e,o], [l,r].
So only the second letter 'o' in baseStr is changed to 'd', the answer is "hdld".
```

**Example 3:**

```
Input: s1 = "leetcode", s2 = "programs", baseStr = "sourcecode"
Output: "aauaaaaada"
Explanation: We group the equivalent characters in s1 and s2 as [a,o,e,r,s,c], [l,p], [g,t] and [d,m], thus all letters in baseStr except 'u' and 'd' are transformed to 'a', the answer is "aauaaaaada".
```

**Constraints:**

- `1 <= s1.length, s2.length, baseStr <= 1000`
- `s1.length == s2.length`
- `s1`, `s2`, and `baseStr` consist of lowercase English letters.

## Hints

- Model these equalities as edges of a graph.
- Group each connected component of the graph and assign each node of this component to the node with the lowest lexicographically character.
- Finally convert the string with the precalculated information.

## Similar Questions

- [字典序最小的生成字符串](https://leetcode.cn/problems/lexicographically-smallest-generated-string/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def smallestEquivalentString(self, s1: str, s2: str, baseStr: str) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string smallestEquivalentString(string s1, string s2, string baseStr) {
        
    }
};
```
