---
id: "500"
slug: "keyboard-row"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","hash-table","string"]
ac_rate: 74.05690943541705
likes: 281
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/keyboard-row/"
leetcode_com_url: "https://leetcode.com/problems/keyboard-row/"
---

# 500. 键盘行 / Keyboard Row

## 中文题目

给你一个字符串数组 `words` ，只返回可以使用在 **美式键盘** 同一行的字母打印出来的单词。键盘如下图所示。

**请注意**，字符串 **不区分大小写**，相同字母的大小写形式都被视为在同一行**。**

**美式键盘** 中：

- 第一行由字符 `"qwertyuiop"` 组成。
- 第二行由字符 `"asdfghjkl"` 组成。
- 第三行由字符 `"zxcvbnm"` 组成。

![American keyboard](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2018/10/12/keyboard.png)

**示例 1：**

**输入：**words = \["Hello","Alaska","Dad","Peace"\]

**输出：**\["Alaska","Dad"\]

**解释：**

由于不区分大小写，`"a"` 和 `"A"` 都在美式键盘的第二行。

**示例 2：**

**输入：**words = \["omk"\]

**输出：**\[\]

**示例 3：**

**输入：**words = \["adsdf","sfd"\]

**输出：**\["adsdf","sfd"\]

**提示：**

- `1 <= words.length <= 20`
- `1 <= words[i].length <= 100`
- `words[i]` 由英文字母（小写和大写字母）组成

## English Statement

Given an array of strings `words`, return *the words that can be typed using letters of the alphabet on only one row of American keyboard like the image below*.

**Note** that the strings are **case-insensitive**, both lowercased and uppercased of the same letter are treated as if they are at the same row.

In the **American keyboard**:

- the first row consists of the characters `"qwertyuiop"`,
- the second row consists of the characters `"asdfghjkl"`, and
- the third row consists of the characters `"zxcvbnm"`.

![](https://assets.leetcode.com/uploads/2018/10/12/keyboard.png)

**Example 1:**

**Input:** words = \["Hello","Alaska","Dad","Peace"\]

**Output:** \["Alaska","Dad"\]

**Explanation:**

Both `"a"` and `"A"` are in the 2nd row of the American keyboard due to case insensitivity.

**Example 2:**

**Input:** words = \["omk"\]

**Output:** \[\]

**Example 3:**

**Input:** words = \["adsdf","sfd"\]

**Output:** \["adsdf","sfd"\]

**Constraints:**

- `1 <= words.length <= 20`
- `1 <= words[i].length <= 100`
- `words[i]` consists of English letters (both lowercase and uppercase).

## Hints

_No hints available._

## Similar Questions

- [出现在屏幕上的字符串序列](https://leetcode.cn/problems/find-the-sequence-of-strings-appeared-on-the-screen/) (Medium)
- [找到初始输入字符串 I](https://leetcode.cn/problems/find-the-original-typed-string-i/) (Easy)
- [找到初始输入字符串 II](https://leetcode.cn/problems/find-the-original-typed-string-ii/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def findWords(self, words: list[str]) -> list[str]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<string> findWords(vector<string>& words) {
        
    }
};
```
