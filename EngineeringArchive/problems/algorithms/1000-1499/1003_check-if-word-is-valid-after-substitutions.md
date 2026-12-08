---
id: "1003"
slug: "check-if-word-is-valid-after-substitutions"
difficulty: "Medium"
category: "Algorithms"
tags: ["stack","string"]
ac_rate: 65.53950332123438
likes: 160
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/check-if-word-is-valid-after-substitutions/"
leetcode_com_url: "https://leetcode.com/problems/check-if-word-is-valid-after-substitutions/"
---

# 1003. 检查替换后的词是否有效 / Check If Word Is Valid After Substitutions

## 中文题目

给你一个字符串 `s` ，请你判断它是否 **有效** 。

字符串 `s` **有效** 需要满足：假设开始有一个空字符串 `t = ""` ，你可以执行 **任意次** 下述操作将 `t` **转换为** `s` ：

- 将字符串 `"abc"` 插入到 `t` 中的任意位置。形式上，`t` 变为 `tleft + "abc" + tright`，其中 `t == tleft + tright` 。注意，`tleft` 和 `tright` 可能为 **空** 。

如果字符串 `s` 有效，则返回 `true`；否则，返回 `false`。

**示例 1：**

```
输入：s = "aabcbc"
输出：true
解释：
"" -> "abc" -> "aabcbc"
因此，"aabcbc" 有效。
```

**示例 2：**

```
输入：s = "abcabcababcc"
输出：true
解释：
"" -> "abc" -> "abcabc" -> "abcabcabc" -> "abcabcababcc"
因此，"abcabcababcc" 有效。
```

**示例 3：**

```
输入：s = "abccba"
输出：false
解释：执行操作无法得到 "abccba" 。
```

**提示：**

- `1 <= s.length <= 2 * 104`
- `s` 由字母 `'a'`、`'b'` 和 `'c'` 组成

## English Statement

Given a string `s`, determine if it is **valid**.

A string `s` is **valid** if, starting with an empty string `t = ""`, you can **transform** `t` **into** `s` after performing the following operation **any number of times**:

- Insert string `"abc"` into any position in `t`. More formally, `t` becomes `tleft + "abc" + tright`, where `t == tleft + tright`. Note that `tleft` and `tright` may be **empty**.

Return `true` *if* `s` *is a **valid** string, otherwise, return* `false`.

**Example 1:**

```
Input: s = "aabcbc"
Output: true
Explanation:
"" -> "abc" -> "aabcbc"
Thus, "aabcbc" is valid.
```

**Example 2:**

```
Input: s = "abcabcababcc"
Output: true
Explanation:
"" -> "abc" -> "abcabc" -> "abcabcabc" -> "abcabcababcc"
Thus, "abcabcababcc" is valid.
```

**Example 3:**

```
Input: s = "abccba"
Output: false
Explanation: It is impossible to get "abccba" using the operation.
```

**Constraints:**

- `1 <= s.length <= 2 * 104`
- `s` consists of letters `'a'`, `'b'`, and `'c'`

## Hints

_No hints available._

## Similar Questions

- [有效的括号](https://leetcode.cn/problems/valid-parentheses/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def isValid(self, s: str) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool isValid(string s) {
        
    }
};
```
