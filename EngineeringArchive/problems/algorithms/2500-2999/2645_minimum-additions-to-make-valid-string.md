---
id: "2645"
slug: "minimum-additions-to-make-valid-string"
difficulty: "Medium"
category: "Algorithms"
tags: ["stack","greedy","string","dynamic-programming"]
ac_rate: 67.1860540191542
likes: 91
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/minimum-additions-to-make-valid-string/"
leetcode_com_url: "https://leetcode.com/problems/minimum-additions-to-make-valid-string/"
---

# 2645. 构造有效字符串的最少插入数 / Minimum Additions to Make Valid String

## 中文题目

给你一个字符串 `word` ，你可以向其中任何位置插入 "a"、"b" 或 "c" 任意次，返回使 `word` **有效** 需要插入的最少字母数。

如果字符串可以由 "abc" 串联多次得到，则认为该字符串 **有效** 。

**示例 1：**

```
输入：word = "b"
输出：2
解释：在 "b" 之前插入 "a" ，在 "b" 之后插入 "c" 可以得到有效字符串 "abc" 。
```

**示例 2：**

```
输入：word = "aaa"
输出：6
解释：在每个 "a" 之后依次插入 "b" 和 "c" 可以得到有效字符串 "abcabcabc" 。
```

**示例 3：**

```
输入：word = "abc"
输出：0
解释：word 已经是有效字符串，不需要进行修改。 
```

**提示：**

- `1 <= word.length <= 50`
- `word` 仅由字母 "a"、"b" 和 "c" 组成。

## English Statement

Given a string `word` to which you can insert letters "a", "b" or "c" anywhere and any number of times, return *the minimum number of letters that must be inserted so that `word` becomes **valid**.*

A string is called **valid** if it can be formed by concatenating the string "abc" several times.

**Example 1:**

```
Input: word = "b"
Output: 2
Explanation: Insert the letter "a" right before "b", and the letter "c" right next to "b" to obtain the valid string "abc".
```

**Example 2:**

```
Input: word = "aaa"
Output: 6
Explanation: Insert letters "b" and "c" next to each "a" to obtain the valid string "abcabcabc".
```

**Example 3:**

```
Input: word = "abc"
Output: 0
Explanation: word is already valid. No modifications are needed. 
```

**Constraints:**

- `1 <= word.length <= 50`
- `word` consists of letters "a", "b" and "c" only.

## Hints

- Maintain a pointer on word and another pointer on string “abc”.
- If the two characters that are being pointed to differ, Increment the answer and the pointer to the string “abc” by one.

## Similar Questions

- [交替合并字符串](https://leetcode.cn/problems/merge-strings-alternately/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def addMinimum(self, word: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int addMinimum(string word) {
        
    }
};
```
