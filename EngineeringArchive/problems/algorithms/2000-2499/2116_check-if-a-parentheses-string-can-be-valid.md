---
id: "2116"
slug: "check-if-a-parentheses-string-can-be-valid"
difficulty: "Medium"
category: "Algorithms"
tags: ["stack","greedy","string","bracket-sequences"]
ac_rate: 45.61464247795781
likes: 104
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/check-if-a-parentheses-string-can-be-valid/"
leetcode_com_url: "https://leetcode.com/problems/check-if-a-parentheses-string-can-be-valid/"
---

# 2116. 判断一个括号字符串是否有效 / Check if a Parentheses String Can Be Valid

## 中文题目

一个括号字符串是只由 `'('` 和 `')'` 组成的 **非空** 字符串。如果一个字符串满足下面 **任意** 一个条件，那么它就是有效的：

- 字符串为 `()`.
- 它可以表示为 `AB`（`A` 与 `B` 连接），其中`A` 和 `B` 都是有效括号字符串。
- 它可以表示为 `(A)` ，其中 `A` 是一个有效括号字符串。

给你一个括号字符串 `s` 和一个字符串 `locked` ，两者长度都为 `n` 。`locked` 是一个二进制字符串，只包含 `'0'` 和 `'1'` 。对于 `locked` 中 **每一个** 下标 `i` ：

- 如果 `locked[i]` 是 `'1'` ，你 **不能** 改变 `s[i]` 。
- 如果 `locked[i]` 是 `'0'` ，你 **可以** 将 `s[i]` 变为 `'('` 或者 `')'` 。

如果你可以将 `s` 变为有效括号字符串，请你返回 `true` ，否则返回 `false` 。

**示例 1：**

![](https://assets.leetcode.com/uploads/2021/11/06/eg1.png)

```
输入：s = "))()))", locked = "010100"
输出：true
解释：locked[1] == '1' 和 locked[3] == '1' ，所以我们无法改变 s[1] 或者 s[3] 。
我们可以将 s[0] 和 s[4] 变为 '(' ，不改变 s[2] 和 s[5] ，使 s 变为有效字符串。
```

**示例 2：**

```
输入：s = "()()", locked = "0000"
输出：true
解释：我们不需要做任何改变，因为 s 已经是有效字符串了。
```

**示例 3：**

```
输入：s = ")", locked = "0"
输出：false
解释：locked 允许改变 s[0] 。
但无论将 s[0] 变为 '(' 或者 ')' 都无法使 s 变为有效字符串。
```

**示例 4：**

```
输入：s = "(((())(((())", locked = "111111010111"
输出：true
解释：locked 允许我们改变 s[6] 和 s[8]。
我们将 s[6] 和 s[8] 改为 ')' 使 s 变为有效字符串。
```

**提示：**

- `n == s.length == locked.length`
- `1 <= n <= 105`
- `s[i]` 要么是 `'('` 要么是 `')'` 。
- `locked[i]` 要么是 `'0'` 要么是 `'1'` 。

## English Statement

A parentheses string is a **non-empty** string consisting only of `'('` and `')'`. It is valid if **any** of the following conditions is **true**:

- It is `()`.
- It can be written as `AB` (`A` concatenated with `B`), where `A` and `B` are valid parentheses strings.
- It can be written as `(A)`, where `A` is a valid parentheses string.

You are given a parentheses string `s` and a string `locked`, both of length `n`. `locked` is a binary string consisting only of `'0'`s and `'1'`s. For **each** index `i` of `locked`,

- If `locked[i]` is `'1'`, you **cannot** change `s[i]`.
- But if `locked[i]` is `'0'`, you **can** change `s[i]` to either `'('` or `')'`.

Return `true` *if you can make `s` a valid parentheses string*. Otherwise, return `false`.

**Example 1:**

![](https://assets.leetcode.com/uploads/2021/11/06/eg1.png)

```
Input: s = "))()))", locked = "010100"
Output: true
Explanation: locked[1] == '1' and locked[3] == '1', so we cannot change s[1] or s[3].
We change s[0] and s[4] to '(' while leaving s[2] and s[5] unchanged to make s valid.
```

**Example 2:**

```
Input: s = "()()", locked = "0000"
Output: true
Explanation: We do not need to make any changes because s is already valid.
```

**Example 3:**

```
Input: s = ")", locked = "0"
Output: false
Explanation: locked permits us to change s[0]. 
Changing s[0] to either '(' or ')' will not make s valid.
```

**Example 4:**

```
Input: s = "(((())(((())", locked = "111111010111"
Output: true
Explanation: locked permits us to change s[6] and s[8]. 
We change s[6] and s[8] to ')' to make s valid.
```

**Constraints:**

- `n == s.length == locked.length`
- `1 <= n <= 105`
- `s[i]` is either `'('` or `')'`.
- `locked[i]` is either `'0'` or `'1'`.

## Hints

- Can an odd length string ever be valid?
- From left to right, if a locked ')' is encountered, it must be balanced with either a locked '(' or an unlocked index on its left. If neither exist, what conclusion can be drawn? If both exist, which one is more preferable to use?
- After the above, we may have locked indices of '(' and additional unlocked indices. How can you balance out the locked '(' now? What if you cannot balance any locked '('?

## Similar Questions

- [有效的括号](https://leetcode.cn/problems/valid-parentheses/) (Easy)
- [括号生成](https://leetcode.cn/problems/generate-parentheses/) (Medium)
- [有效的括号字符串](https://leetcode.cn/problems/valid-parenthesis-string/) (Medium)
- [移除无效的括号](https://leetcode.cn/problems/minimum-remove-to-make-valid-parentheses/) (Medium)
- [检查是否有合法括号字符串路径](https://leetcode.cn/problems/check-if-there-is-a-valid-parentheses-string-path/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def canBeValid(self, s: str, locked: str) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool canBeValid(string s, string locked) {
        
    }
};
```
