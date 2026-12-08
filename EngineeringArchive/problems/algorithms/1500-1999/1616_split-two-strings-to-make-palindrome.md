---
id: "1616"
slug: "split-two-strings-to-make-palindrome"
difficulty: "Medium"
category: "Algorithms"
tags: ["two-pointers","string"]
ac_rate: 38.91784181483752
likes: 179
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/split-two-strings-to-make-palindrome/"
leetcode_com_url: "https://leetcode.com/problems/split-two-strings-to-make-palindrome/"
---

# 1616. 分割两个字符串得到回文串 / Split Two Strings to Make Palindrome

## 中文题目

给你两个字符串 `a` 和 `b` ，它们长度相同。请你选择一个下标，将两个字符串都在 **相同的下标** 分割开。由 `a` 可以得到两个字符串： `aprefix` 和 `asuffix` ，满足 `a = aprefix + asuffix`<sub> </sub>，同理，由 `b` 可以得到两个字符串 `bprefix` 和 `bsuffix` ，满足 `b = bprefix + bsuffix` 。请你判断 `aprefix + bsuffix` 或者 `bprefix + asuffix` 能否构成回文串。

当你将一个字符串 `s` 分割成 `sprefix` 和 `ssuffix` 时， `ssuffix` 或者 `sprefix` 可以为空。比方说， `s = "abc"` 那么 `"" + "abc"` ， `"a" + "bc" `， `"ab" + "c"` 和 `"abc" + ""` 都是合法分割。

如果 **能构成回文字符串** ，那么请返回 `true`，否则返回 `false` 。

**注意**， `x + y` 表示连接字符串 `x` 和 `y` 。

**示例 1：**

```
输入：a = "x", b = "y"
输出：true
解释：如果 a 或者 b 是回文串，那么答案一定为 true ，因为你可以如下分割：
aprefix = "", asuffix = "x"
bprefix = "", bsuffix = "y"
那么 aprefix + bsuffix = "" + "y" = "y" 是回文串。
```

**示例 2：**

```
输入：a = "xbdef", b = "xecab"
输出：false
```

**示例 3：**

```
输入：a = "ulacfd", b = "jizalu"
输出：true
解释：在下标为 3 处分割：
aprefix = "ula", asuffix = "cfd"
bprefix = "jiz", bsuffix = "alu"
那么 aprefix + bsuffix = "ula" + "alu" = "ulaalu" 是回文串。
```

**提示：**

- `1 <= a.length, b.length <= 105`
- `a.length == b.length`
- `a` 和 `b` 都只包含小写英文字母

## English Statement

You are given two strings `a` and `b` of the same length. Choose an index and split both strings **at the same index**, splitting `a` into two strings: `aprefix` and `asuffix` where `a = aprefix + asuffix`, and splitting `b` into two strings: `bprefix` and `bsuffix` where `b = bprefix + bsuffix`. Check if `aprefix + bsuffix` or `bprefix + asuffix` forms a palindrome.

When you split a string `s` into `sprefix` and `ssuffix`, either `ssuffix` or `sprefix` is allowed to be empty. For example, if `s = "abc"`, then `"" + "abc"`, `"a" + "bc"`, `"ab" + "c"` , and `"abc" + ""` are valid splits.

Return `true` *if it is possible to form* *a palindrome string, otherwise return* `false`.

**Notice** that `x + y` denotes the concatenation of strings `x` and `y`.

**Example 1:**

```
Input: a = "x", b = "y"
Output: true
Explaination: If either a or b are palindromes the answer is true since you can split in the following way:
aprefix = "", asuffix = "x"
bprefix = "", bsuffix = "y"
Then, aprefix + bsuffix = "" + "y" = "y", which is a palindrome.
```

**Example 2:**

```
Input: a = "xbdef", b = "xecab"
Output: false
```

**Example 3:**

```
Input: a = "ulacfd", b = "jizalu"
Output: true
Explaination: Split them at index 3:
aprefix = "ula", asuffix = "cfd"
bprefix = "jiz", bsuffix = "alu"
Then, aprefix + bsuffix = "ula" + "alu" = "ulaalu", which is a palindrome.
```

**Constraints:**

- `1 <= a.length, b.length <= 105`
- `a.length == b.length`
- `a` and `b` consist of lowercase English letters

## Hints

- Try finding the largest prefix from a that matches a suffix in b
- Try string matching

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def checkPalindromeFormation(self, a: str, b: str) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool checkPalindromeFormation(string a, string b) {
        
    }
};
```
