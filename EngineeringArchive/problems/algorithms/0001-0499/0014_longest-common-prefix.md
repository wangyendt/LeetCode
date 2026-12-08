---
id: "14"
slug: "longest-common-prefix"
difficulty: "Easy"
category: "Algorithms"
tags: ["trie","array","string"]
ac_rate: 45.327892885323685
likes: 3566
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/longest-common-prefix/"
leetcode_com_url: "https://leetcode.com/problems/longest-common-prefix/"
---

# 14. 最长公共前缀 / Longest Common Prefix

## 中文题目

编写一个函数来查找字符串数组中的最长公共前缀。

如果不存在公共前缀，返回空字符串 `""`。

**示例 1：**

```
输入：strs = ["flower","flow","flight"]
输出："fl"
```

**示例 2：**

```
输入：strs = ["dog","racecar","car"]
输出：""
解释：输入不存在公共前缀。
```

**提示：**

- `1 <= strs.length <= 200`
- `0 <= strs[i].length <= 200`
- `strs[i]` 如果非空，则仅由小写英文字母组成

## English Statement

Write a function to find the longest common prefix string amongst an array of strings.

If there is no common prefix, return an empty string `""`.

**Example 1:**

```
Input: strs = ["flower","flow","flight"]
Output: "fl"
```

**Example 2:**

```
Input: strs = ["dog","racecar","car"]
Output: ""
Explanation: There is no common prefix among the input strings.
```

**Constraints:**

- `1 <= strs.length <= 200`
- `0 <= strs[i].length <= 200`
- `strs[i]` consists of only lowercase English letters if it is non-empty.

## Hints

_No hints available._

## Similar Questions

- [大于等于顺序前缀和的最小缺失整数](https://leetcode.cn/problems/smallest-missing-integer-greater-than-sequential-prefix-sum/) (Easy)
- [最长公共前缀的长度](https://leetcode.cn/problems/find-the-length-of-the-longest-common-prefix/) (Medium)
- [最长公共后缀查询](https://leetcode.cn/problems/longest-common-suffix-queries/) (Hard)
- [最多删除一次后的最长公共前缀](https://leetcode.cn/problems/longest-common-prefix-after-at-most-one-removal/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string longestCommonPrefix(vector<string>& strs) {
        
    }
};
```
