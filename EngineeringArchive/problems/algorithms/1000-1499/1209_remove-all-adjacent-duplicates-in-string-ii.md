---
id: "1209"
slug: "remove-all-adjacent-duplicates-in-string-ii"
difficulty: "Medium"
category: "Algorithms"
tags: ["stack","string"]
ac_rate: 55.53070788456795
likes: 270
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/remove-all-adjacent-duplicates-in-string-ii/"
leetcode_com_url: "https://leetcode.com/problems/remove-all-adjacent-duplicates-in-string-ii/"
---

# 1209. 删除字符串中的所有相邻重复项 II / Remove All Adjacent Duplicates in String II

## 中文题目

给你一个字符串 `s`，「`k` 倍重复项删除操作」将会从 `s` 中选择 `k` 个相邻且相等的字母，并删除它们，使被删去的字符串的左侧和右侧连在一起。

你需要对 `s` 重复进行无限次这样的删除操作，直到无法继续为止。

在执行完所有删除操作后，返回最终得到的字符串。

本题答案保证唯一。

**示例 1：**

```
输入：s = "abcd", k = 2
输出："abcd"
解释：没有要删除的内容。
```

**示例 2：**

```
输入：s = "deeedbbcccbdaa", k = 3
输出："aa"
解释： 
先删除 "eee" 和 "ccc"，得到 "ddbbbdaa"
再删除 "bbb"，得到 "dddaa"
最后删除 "ddd"，得到 "aa"
```

**示例 3：**

```
输入：s = "pbbcggttciiippooaais", k = 2
输出："ps"
```

**提示：**

- `1 <= s.length <= 10^5`
- `2 <= k <= 10^4`
- `s` 中只含有小写英文字母。

## English Statement

You are given a string `s` and an integer `k`, a `k` **duplicate removal** consists of choosing `k` adjacent and equal letters from `s` and removing them, causing the left and the right side of the deleted substring to concatenate together.

We repeatedly make `k` **duplicate removals** on `s` until we no longer can.

Return *the final string after all such duplicate removals have been made*. It is guaranteed that the answer is **unique**.

**Example 1:**

```
Input: s = "abcd", k = 2
Output: "abcd"
Explanation: There's nothing to delete.
```

**Example 2:**

```
Input: s = "deeedbbcccbdaa", k = 3
Output: "aa"
Explanation: 
First delete "eee" and "ccc", get "ddbbbdaa"
Then delete "bbb", get "dddaa"
Finally delete "ddd", get "aa"
```

**Example 3:**

```
Input: s = "pbbcggttciiippooaais", k = 2
Output: "ps"
```

**Constraints:**

- `1 <= s.length <= 105`
- `2 <= k <= 104`
- `s` only contains lowercase English letters.

## Hints

- Use a stack to store the characters, when there are k same characters, delete them.
- To make it more efficient, use a pair to store the value and the count of each character.

## Similar Questions

- [删除字符串中的所有相邻重复项](https://leetcode.cn/problems/remove-all-adjacent-duplicates-in-string/) (Easy)
- [替换数组中的非互质数](https://leetcode.cn/problems/replace-non-coprime-numbers-in-array/) (Hard)
- [最小化字符串长度](https://leetcode.cn/problems/minimize-string-length/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def removeDuplicates(self, s: str, k: int) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string removeDuplicates(string s, int k) {
        
    }
};
```
