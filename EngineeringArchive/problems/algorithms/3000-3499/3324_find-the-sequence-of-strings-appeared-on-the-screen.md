---
id: "3324"
slug: "find-the-sequence-of-strings-appeared-on-the-screen"
difficulty: "Medium"
category: "Algorithms"
tags: ["string","simulation"]
ac_rate: 81.60628662759723
likes: 7
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-the-sequence-of-strings-appeared-on-the-screen/"
leetcode_com_url: "https://leetcode.com/problems/find-the-sequence-of-strings-appeared-on-the-screen/"
---

# 3324. 出现在屏幕上的字符串序列 / Find the Sequence of Strings Appeared on the Screen

## 中文题目

给你一个字符串 `target`。

Alice 将会使用一种特殊的键盘在她的电脑上输入 `target`，这个键盘 **只有两个** 按键：

- 按键 1：在屏幕上的字符串后追加字符 `'a'`。
- 按键 2：将屏幕上字符串的 **最后一个** 字符更改为英文字母表中的 **下一个** 字符。例如，`'c'` 变为 `'d'`，`'z'` 变为 `'a'`。

**注意**，最初屏幕上是一个*空*字符串 `""`，所以她 **只能** 按按键 1。

请你考虑按键次数 **最少** 的情况，按字符串出现顺序，返回 Alice 输入 `target` 时屏幕上出现的所有字符串列表。

**示例 1：**

**输入：** target = "abc"

**输出：** \["a","aa","ab","aba","abb","abc"\]

**解释：**

Alice 按键的顺序如下：

- 按下按键 1，屏幕上的字符串变为 `"a"`。
- 按下按键 1，屏幕上的字符串变为 `"aa"`。
- 按下按键 2，屏幕上的字符串变为 `"ab"`。
- 按下按键 1，屏幕上的字符串变为 `"aba"`。
- 按下按键 2，屏幕上的字符串变为 `"abb"`。
- 按下按键 2，屏幕上的字符串变为 `"abc"`。

**示例 2：**

**输入：** target = "he"

**输出：** \["a","b","c","d","e","f","g","h","ha","hb","hc","hd","he"\]

**提示：**

- `1 <= target.length <= 400`
- `target` 仅由小写英文字母组成。

## English Statement

You are given a string `target`.

Alice is going to type `target` on her computer using a special keyboard that has **only two** keys:

- Key 1 appends the character `"a"` to the string on the screen.
- Key 2 changes the **last** character of the string on the screen to its **next** character in the English alphabet. For example, `"c"` changes to `"d"` and `"z"` changes to `"a"`.

**Note** that initially there is an *empty* string `""` on the screen, so she can **only** press key 1.

Return a list of *all* strings that appear on the screen as Alice types `target`, in the order they appear, using the **minimum** key presses.

**Example 1:**

**Input:** target = "abc"

**Output:** \["a","aa","ab","aba","abb","abc"\]

**Explanation:**

The sequence of key presses done by Alice are:

- Press key 1, and the string on the screen becomes `"a"`.
- Press key 1, and the string on the screen becomes `"aa"`.
- Press key 2, and the string on the screen becomes `"ab"`.
- Press key 1, and the string on the screen becomes `"aba"`.
- Press key 2, and the string on the screen becomes `"abb"`.
- Press key 2, and the string on the screen becomes `"abc"`.

**Example 2:**

**Input:** target = "he"

**Output:** \["a","b","c","d","e","f","g","h","ha","hb","hc","hd","he"\]

**Constraints:**

- `1 <= target.length <= 400`
- `target` consists only of lowercase English letters.

## Hints

- Append the character `'a'` using key 1.
- Convert it to the required character using key 2.

## Similar Questions

- [键盘行](https://leetcode.cn/problems/keyboard-row/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def stringSequence(self, target: str) -> List[str]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<string> stringSequence(string target) {
        
    }
};
```
