---
id: "844"
slug: "backspace-string-compare"
difficulty: "Easy"
category: "Algorithms"
tags: ["stack","two-pointers","string","simulation"]
ac_rate: 48.07532152332457
likes: 885
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/backspace-string-compare/"
leetcode_com_url: "https://leetcode.com/problems/backspace-string-compare/"
---

# 844. 比较含退格的字符串 / Backspace String Compare

## 中文题目

给定 `s` 和 `t` 两个字符串，当它们分别被输入到空白的文本编辑器后，如果两者相等，返回 `true` 。`#` 代表退格字符。

**注意：**如果对空文本输入退格字符，文本继续为空。

**示例 1：**

```
输入：s = "ab#c", t = "ad#c"
输出：true
解释：s 和 t 都会变成 "ac"。
```

**示例 2：**

```
输入：s = "ab##", t = "c#d#"
输出：true
解释：s 和 t 都会变成 ""。
```

**示例 3：**

```
输入：s = "a#c", t = "b"
输出：false
解释：s 会变成 "c"，但 t 仍然是 "b"。
```

**提示：**

- `1 <= s.length, t.length <= 200`
- `s` 和 `t` 只含有小写字母以及字符 `'#'`

**进阶：**

- 你可以用 `O(n)` 的时间复杂度和 `O(1)` 的空间复杂度解决该问题吗？

## English Statement

Given two strings `s` and `t`, return `true` *if they are equal when both are typed into empty text editors*. `'#'` means a backspace character.

Note that after backspacing an empty text, the text will continue empty.

**Example 1:**

```
Input: s = "ab#c", t = "ad#c"
Output: true
Explanation: Both s and t become "ac".
```

**Example 2:**

```
Input: s = "ab##", t = "c#d#"
Output: true
Explanation: Both s and t become "".
```

**Example 3:**

```
Input: s = "a#c", t = "b"
Output: false
Explanation: s becomes "c" while t becomes "b".
```

**Constraints:**

- `1 <= s.length, t.length <= 200`
- `s` and `t` only contain lowercase letters and `'#'` characters.

**Follow up:** Can you solve it in `O(n)` time and `O(1)` space?

## Hints

_No hints available._

## Similar Questions

- [文件夹操作日志搜集器](https://leetcode.cn/problems/crawler-log-folder/) (Easy)
- [从字符串中移除星号](https://leetcode.cn/problems/removing-stars-from-a-string/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool backspaceCompare(string s, string t) {
        
    }
};
```
