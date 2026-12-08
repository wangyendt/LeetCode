---
id: "2390"
slug: "removing-stars-from-a-string"
difficulty: "Medium"
category: "Algorithms"
tags: ["stack","string","simulation"]
ac_rate: 78.4507670526173
likes: 103
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/removing-stars-from-a-string/"
leetcode_com_url: "https://leetcode.com/problems/removing-stars-from-a-string/"
---

# 2390. 从字符串中移除星号 / Removing Stars From a String

## 中文题目

给你一个包含若干星号 `*` 的字符串 `s` 。

在一步操作中，你可以：

- 选中 `s` 中的一个星号。
- 移除星号 **左侧** 最近的那个 **非星号** 字符，并移除该星号自身。

返回移除 **所有** 星号之后的字符串**。**

**注意：**

- 生成的输入保证总是可以执行题面中描述的操作。
- 可以证明结果字符串是唯一的。

**示例 1：**

```
输入：s = "leet**cod*e"
输出："lecoe"
解释：从左到右执行移除操作：
- 距离第 1 个星号最近的字符是 "leet**cod*e" 中的 't' ，s 变为 "lee*cod*e" 。
- 距离第 2 个星号最近的字符是 "lee*cod*e" 中的 'e' ，s 变为 "lecod*e" 。
- 距离第 3 个星号最近的字符是 "lecod*e" 中的 'd' ，s 变为 "lecoe" 。
不存在其他星号，返回 "lecoe" 。
```

**示例 2：**

```
输入：s = "erase*****"
输出：""
解释：整个字符串都会被移除，所以返回空字符串。
```

**提示：**

- `1 <= s.length <= 105`
- `s` 由小写英文字母和星号 `*` 组成
- `s` 可以执行上述操作

## English Statement

You are given a string `s`, which contains stars `*`.

In one operation, you can:

- Choose a star in `s`.
- Remove the closest **non-star** character to its **left**, as well as remove the star itself.

Return *the string after **all** stars have been removed*.

**Note:**

- The input will be generated such that the operation is always possible.
- It can be shown that the resulting string will always be unique.

**Example 1:**

```
Input: s = "leet**cod*e"
Output: "lecoe"
Explanation: Performing the removals from left to right:
- The closest character to the 1st star is 't' in "leet**cod*e". s becomes "lee*cod*e".
- The closest character to the 2nd star is 'e' in "lee*cod*e". s becomes "lecod*e".
- The closest character to the 3rd star is 'd' in "lecod*e". s becomes "lecoe".
There are no more stars, so we return "lecoe".
```

**Example 2:**

```
Input: s = "erase*****"
Output: ""
Explanation: The entire string is removed, so we return an empty string.
```

**Constraints:**

- `1 <= s.length <= 105`
- `s` consists of lowercase English letters and stars `*`.
- The operation above can be performed on `s`.

## Hints

- What data structure could we use to efficiently perform these removals?
- Use a stack to store the characters. Pop one character off the stack at each star. Otherwise, we push the character onto the stack.

## Similar Questions

- [比较含退格的字符串](https://leetcode.cn/problems/backspace-string-compare/) (Easy)
- [删除字符串中的所有相邻重复项](https://leetcode.cn/problems/remove-all-adjacent-duplicates-in-string/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def removeStars(self, s: str) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string removeStars(string s) {
        
    }
};
```
