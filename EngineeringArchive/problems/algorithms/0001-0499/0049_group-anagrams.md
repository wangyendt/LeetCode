---
id: "49"
slug: "group-anagrams"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","hash-table","string","sorting"]
ac_rate: 69.31364051128516
likes: 2906
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/group-anagrams/"
leetcode_com_url: "https://leetcode.com/problems/group-anagrams/"
---

# 49. 字母异位词分组 / Group Anagrams

## 中文题目

给你一个字符串数组，请你将 字母异位词 组合在一起。可以按任意顺序返回结果列表。

**示例 1:**

**输入:** strs = \["eat", "tea", "tan", "ate", "nat", "bat"\]

**输出:** \[\["bat"\],\["nat","tan"\],\["ate","eat","tea"\]\]

**解释：**

- 在 strs 中没有字符串可以通过重新排列来形成 `"bat"`。
- 字符串 `"nat"` 和 `"tan"` 是字母异位词，因为它们可以重新排列以形成彼此。
- 字符串 `"ate"` ，`"eat"` 和 `"tea"` 是字母异位词，因为它们可以重新排列以形成彼此。

**示例 2:**

**输入:** strs = \[""\]

**输出:** \[\[""\]\]

**示例 3:**

**输入:** strs = \["a"\]

**输出:** \[\["a"\]\]

**提示：**

- `1 <= strs.length <= 104`
- `0 <= strs[i].length <= 100`
- `strs[i]` 仅包含小写字母

## English Statement

Given an array of strings `strs`, group the anagrams together. You can return the answer in **any order**.

**Example 1:**

**Input:** strs = \["eat","tea","tan","ate","nat","bat"\]

**Output:** \[\["bat"\],\["nat","tan"\],\["ate","eat","tea"\]\]

**Explanation:**

- There is no string in strs that can be rearranged to form `"bat"`.
- The strings `"nat"` and `"tan"` are anagrams as they can be rearranged to form each other.
- The strings `"ate"`, `"eat"`, and `"tea"` are anagrams as they can be rearranged to form each other.

**Example 2:**

**Input:** strs = \[""\]

**Output:** \[\[""\]\]

**Example 3:**

**Input:** strs = \["a"\]

**Output:** \[\["a"\]\]

**Constraints:**

- `1 <= strs.length <= 104`
- `0 <= strs[i].length <= 100`
- `strs[i]` consists of lowercase English letters.

## Hints

_No hints available._

## Similar Questions

- [有效的字母异位词](https://leetcode.cn/problems/valid-anagram/) (Easy)
- [移位字符串分组](https://leetcode.cn/problems/group-shifted-strings/) (Medium)
- [移除字母异位词后的结果数组](https://leetcode.cn/problems/find-resultant-array-after-removing-anagrams/) (Easy)
- [统计同位异构字符串数目](https://leetcode.cn/problems/count-anagrams/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<vector<string>> groupAnagrams(vector<string>& strs) {
        
    }
};
```
