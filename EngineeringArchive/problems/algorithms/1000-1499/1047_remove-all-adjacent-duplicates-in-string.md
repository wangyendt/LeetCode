---
id: "1047"
slug: "remove-all-adjacent-duplicates-in-string"
difficulty: "Easy"
category: "Algorithms"
tags: ["stack","string"]
ac_rate: 73.58446104054472
likes: 751
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/remove-all-adjacent-duplicates-in-string/"
leetcode_com_url: "https://leetcode.com/problems/remove-all-adjacent-duplicates-in-string/"
---

# 1047. 删除字符串中的所有相邻重复项 / Remove All Adjacent Duplicates In String

## 中文题目

给出由小写字母组成的字符串 `s`，**重复项删除操作** 会选择两个相邻且相同的字母，并删除它们。

在 `s` 上反复执行重复项删除操作，直到无法继续删除。

在完成所有重复项删除操作后返回最终的字符串。答案保证唯一。

**示例 1：**

```
输入："abbaca"
输出："ca"
解释：
例如，在 "abbaca" 中，我们可以删除 "bb" 由于两字母相邻且相同，这是此时唯一可以执行删除操作的重复项。之后我们得到字符串 "aaca"，其中又只有 "aa" 可以执行重复项删除操作，所以最后的字符串为 "ca"。
```

**示例 2：**

```
输入：s = "azxxzy"
输出："ay"
```

**提示：**

- `1 <= s.length <= 105`
- `s` 仅由小写英文字母组成。

## English Statement

You are given a string `s` consisting of lowercase English letters. A **duplicate removal** consists of choosing two **adjacent** and **equal** letters and removing them.

We repeatedly make **duplicate removals** on `s` until we no longer can.

Return *the final string after all such duplicate removals have been made*. It can be proven that the answer is **unique**.

**Example 1:**

```
Input: s = "abbaca"
Output: "ca"
Explanation: 
For example, in "abbaca" we could remove "bb" since the letters are adjacent and equal, and this is the only possible move.  The result of this move is that the string is "aaca", of which only "aa" is possible, so the final string is "ca".
```

**Example 2:**

```
Input: s = "azxxzy"
Output: "ay"
```

**Constraints:**

- `1 <= s.length <= 105`
- `s` consists of lowercase English letters.

## Hints

- Use a stack to process everything greedily.

## Similar Questions

- [删除字符串中的所有相邻重复项 II](https://leetcode.cn/problems/remove-all-adjacent-duplicates-in-string-ii/) (Medium)
- [从字符串中移除星号](https://leetcode.cn/problems/removing-stars-from-a-string/) (Medium)
- [最小化字符串长度](https://leetcode.cn/problems/minimize-string-length/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def removeDuplicates(self, s: str) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string removeDuplicates(string s) {
        
    }
};
```
