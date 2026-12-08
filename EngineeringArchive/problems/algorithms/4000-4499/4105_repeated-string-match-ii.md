---
id: "4105"
slug: "repeated-string-match-ii"
difficulty: "Hard"
category: "Algorithms"
tags: ["math","string","number-theory","string-matching"]
ac_rate: 47.59615384615385
likes: 0
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/repeated-string-match-ii/"
leetcode_com_url: "https://leetcode.com/problems/repeated-string-match-ii/"
---

# 4105. 重复字符串匹配 II / Repeated String Match II

## 中文题目

给你两个由小写英文字母组成的字符串 `a` 和 `b`，以及两个整数 `x` 和 `y`。

如果将 `b` **重复恰好** `y` 次得到的字符串 (`b * y`) 是将 `a` **重复恰好** `x` 次得到的字符串 (`a * x`) 的 **子串** ，返回 `true`。否则，返回 `false`。

**子串** 是字符串内连续的 **非空** 字符序列。

**示例 1：**

**输入：** a = "ab", b = "abab", x = 2, y = 1

**输出：** true

**解释：**

- `a * x = "ab" * 2 = "abab"`
- `b * y = "abab" * 1 = "abab"`
- 它们完全相同，因此 `b * y` 是 `a * x` 的子串。所以，答案是 `true`。

**示例 2：**

**输入：** a = "abc", b = "bc", x = 2, y = 3

**输出：** false

**解释：**

- `a * x = "abc" * 2 = "abcabc"`
- `b * y = "bc" * 3 = "bcbcbc"`
- 答案是 `false`，因为 `b * y = "bcbcbc"` 不是 `a * x = "abcabc"` 的子串。

**示例 3：**

**输入：** a = "abcd", b = "cdab", x = 2, y = 1

**输出：** true

**解释：**

- `a * x = "abcd" * 2 = "abcdabcd"`
- `b * y = "cdab"` 出现在 `a * x = "abcdabcd"` 的下标 `[2..5]` 处。因此，答案是 `true`。

**提示：**

- `1 <= a.length <= 100`
- `1 <= b.length <= 100`
- `1 <= x <= 109`
- `1 <= y <= 109`
- `a` 和 `b` 仅由小写英文字母组成。

## English Statement

You are given two strings `a` and `b` consisting of lowercase English letters, and two integers `x` and `y`.

Return `true` if the string formed by repeating `b` **exactly** `y` times (`b * y`) is a **substring** of the string formed by repeating `a` **exactly** `x` times (`a * x`). Otherwise, return `false`.

**Example 1:**

**Input:** a = "ab", b = "abab", x = 2, y = 1

**Output:** true

**Explanation:**

- `a * x = "ab" * 2 = "abab"`
- `b * y = "abab" * 1 = "abab"`
- They are identical, so `b * y` is a substring of `a * x`. Thus, the answer is `true`.

**Example 2:**

**Input:** a = "abc", b = "bc", x = 2, y = 3

**Output:** false

**Explanation:**

- `a * x = "abc" * 2 = "abcabc"`
- `b * y = "bc" * 3 = "bcbcbc"`
- The answer is `false` as `b * y = "bcbcbc"` is not a substring of `a * x = "abcabc"`.

**Example 3:**

**Input:** a = "abcd", b = "cdab", x = 2, y = 1

**Output:** true

**Explanation:**

- `a * x = "abcd" * 2 = "abcdabcd"`
- `b * y = "cdab"` appears in `a * x = "abcdabcd"` at indices `[2..5]`. Thus, the answer is `true`.

**Constraints:**

- `1 <= a.length <= 100`
- `1 <= b.length <= 100`
- `1 <= x <= 109`
- `1 <= y <= 109`​​​​​​​
- `a` and `b` consist of lowercase English letters.

## Hints

- Let `A = a.length`, `B = b.length`, `N = A * x`, and `L = B * y`. Use 64-bit arithmetic. If `L > N`, a match is impossible.
- It is enough to consider starting offsets 0 through `A - 1`. Starts with the same remainder modulo `A` see the same repeated characters, and the earliest such start leaves the most available space. Only consider offsets satisfying `offset + L <= N`.
- At a fixed offset, compare `a[(offset + t) % A]` with `b[t % B]`. The pair of positions repeats after `lcm(A, B)` characters.
- For each feasible offset, compare only the first `min(L, lcm(A, B))` characters. If they all match, the entire repeated string matches there. Since both original strings have length at most 100, these comparisons are small even when `x` and `y` are huge.

## Similar Questions

- [重复叠加字符串匹配](https://leetcode.cn/problems/repeated-string-match/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def repeatedStringMatch(self, a: str, b: str, x: int, y: int) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool repeatedStringMatch(string a, string b, int x, int y) {
        
    }
};
```
