---
id: "2810"
slug: "faulty-keyboard"
difficulty: "Easy"
category: "Algorithms"
tags: ["string","simulation"]
ac_rate: 84.24733376070867
likes: 57
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/faulty-keyboard/"
leetcode_com_url: "https://leetcode.com/problems/faulty-keyboard/"
---

# 2810. 故障键盘 / Faulty Keyboard

## 中文题目

你的笔记本键盘存在故障，每当你在上面输入字符 `'i'` 时，它会反转你所写的字符串。而输入其他字符则可以正常工作。

给你一个下标从 **0** 开始的字符串 `s` ，请你用故障键盘依次输入每个字符。

返回最终笔记本屏幕上输出的字符串。

**示例 1：**

```
输入：s = "string"
输出："rtsng"
解释：
输入第 1 个字符后，屏幕上的文本是："s" 。
输入第 2 个字符后，屏幕上的文本是："st" 。
输入第 3 个字符后，屏幕上的文本是："str" 。
因为第 4 个字符是 'i' ，屏幕上的文本被反转，变成 "rts" 。
输入第 5 个字符后，屏幕上的文本是："rtsn" 。
输入第 6 个字符后，屏幕上的文本是： "rtsng" 。
因此，返回 "rtsng" 。
```

**示例 2：**

```
输入：s = "poiinter"
输出："ponter"
解释：
输入第 1 个字符后，屏幕上的文本是："p" 。
输入第 2 个字符后，屏幕上的文本是："po" 。
因为第 3 个字符是 'i' ，屏幕上的文本被反转，变成 "op" 。
因为第 4 个字符是 'i' ，屏幕上的文本被反转，变成 "po" 。
输入第 5 个字符后，屏幕上的文本是："pon" 。
输入第 6 个字符后，屏幕上的文本是："pont" 。
输入第 7 个字符后，屏幕上的文本是："ponte" 。
输入第 8 个字符后，屏幕上的文本是："ponter" 。
因此，返回 "ponter" 。
```

**提示：**

- `1 <= s.length <= 100`
- `s` 由小写英文字母组成
- `s[0] != 'i'`

## English Statement

Your laptop keyboard is faulty, and whenever you type a character `'i'` on it, it reverses the string that you have written. Typing other characters works as expected.

You are given a **0-indexed** string `s`, and you type each character of `s` using your faulty keyboard.

Return *the final string that will be present on your laptop screen.*

**Example 1:**

```
Input: s = "string"
Output: "rtsng"
Explanation: 
After typing first character, the text on the screen is "s".
After the second character, the text is "st". 
After the third character, the text is "str".
Since the fourth character is an 'i', the text gets reversed and becomes "rts".
After the fifth character, the text is "rtsn". 
After the sixth character, the text is "rtsng". 
Therefore, we return "rtsng".
```

**Example 2:**

```
Input: s = "poiinter"
Output: "ponter"
Explanation: 
After the first character, the text on the screen is "p".
After the second character, the text is "po". 
Since the third character you type is an 'i', the text gets reversed and becomes "op". 
Since the fourth character you type is an 'i', the text gets reversed and becomes "po".
After the fifth character, the text is "pon".
After the sixth character, the text is "pont". 
After the seventh character, the text is "ponte". 
After the eighth character, the text is "ponter". 
Therefore, we return "ponter".
```

**Constraints:**

- `1 <= s.length <= 100`
- `s` consists of lowercase English letters.
- `s[0] != 'i'`

## Hints

- Try to build a new string by traversing the given string and reversing whenever you get the character ‘i’.

## Similar Questions

- [反转字符串中的元音字母](https://leetcode.cn/problems/reverse-vowels-of-a-string/) (Easy)
- [反转字符串 II](https://leetcode.cn/problems/reverse-string-ii/) (Easy)
- [仅仅反转字母](https://leetcode.cn/problems/reverse-only-letters/) (Easy)
- [找到初始输入字符串 I](https://leetcode.cn/problems/find-the-original-typed-string-i/) (Easy)
- [找到初始输入字符串 II](https://leetcode.cn/problems/find-the-original-typed-string-ii/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def finalString(self, s: str) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string finalString(string s) {
        
    }
};
```
