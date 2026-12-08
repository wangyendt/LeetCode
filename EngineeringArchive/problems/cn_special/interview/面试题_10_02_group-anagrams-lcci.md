---
id: "面试题 10.02"
slug: "group-anagrams-lcci"
difficulty: "Medium"
category: "LCCI"
tags: ["array","hash-table","string","sorting"]
ac_rate: 74.64057315959033
likes: 117
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/group-anagrams-lcci/"
leetcode_com_url: "https://leetcode.com/problems/group-anagrams-lcci/"
---

# 面试题 10.02. 变位词组 / Group Anagrams LCCI

## 中文题目

编写一种方法，对字符串数组进行排序，将所有变位词组合在一起。变位词是指字母相同，但排列不同的字符串。

**注意：**本题相对原题稍作修改

**示例：**

```
输入：["eat", "tea", "tan", "ate", "nat", "bat"],
输出：
[
  ["ate","eat","tea"],
  ["nat","tan"],
  ["bat"]
]
```

**说明：**

- 所有输入均为小写字母。
- 不考虑答案输出的顺序。

## English Statement

Write a method to sort an array of strings so that all the anagrams are in the same group.

**Note:** This problem is slightly different from the original one the book.

**Example:**

```
Input: ["eat", "tea", "tan", "ate", "nat", "bat"],
Output:
[
  ["ate","eat","tea"],
  ["nat","tan"],
  ["bat"]
]
```

**Notes:**

- All inputs will be in lowercase.
- The order of your output does not matter.

## Hints

- 你如何检查两个单词是否互为变位词？想一想如何定义“变位词”。用你自己的话来解释一下。
- 两个单词互为变位词是指含有相同的字符，但顺序不同。怎么才能把字符排好序呢？
- 你能利用标准排序算法吗？
- 你真的需要真正的排序吗？或者仅需重新组织列表就够了？

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<vector<string>> groupAnagrams(vector<string>& strs) {
        
    }
};
```
