---
id: "面试题 17.17"
slug: "multi-search-lcci"
difficulty: "Medium"
category: "LCCI"
tags: ["trie","array","hash-table","string","string-matching","sliding-window"]
ac_rate: 45.01149060939853
likes: 57
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/multi-search-lcci/"
leetcode_com_url: "https://leetcode.com/problems/multi-search-lcci/"
---

# 面试题 17.17. 多次搜索 / Multi Search LCCI

## 中文题目

给定一个较长字符串`big`和一个包含较短字符串的数组`smalls`，设计一个方法，根据`smalls`中的每一个较短字符串，对`big`进行搜索。输出`smalls`中的字符串在`big`里出现的所有位置`positions`，其中`positions[i]`为`smalls[i]`出现的所有位置。

**示例：**

```
输入：
big = "mississippi"
smalls = ["is","ppi","hi","sis","i","ssippi"]
输出： [[1,4],[8],[],[3],[1,4,7,10],[5]]
```

**提示：**

- `0 <= len(big) <= 1000`
- `0 <= len(smalls[i]) <= 1000`
- `smalls`的总字符数不会超过 `106`。
- 你可以认为`smalls`中没有重复字符串。
- 所有出现的字符均为英文小写字母。

## English Statement

Given a string band an array of smaller strings T, design a method to search b for each small string in T. Output `positions` of all strings in `smalls` that appear in `big`, where `positions[i]` is all positions of `smalls[i]`.

**Example:**

```
Input: 
big = "mississippi"
smalls = ["is","ppi","hi","sis","i","ssippi"]
Output:  [[1,4],[8],[],[3],[1,4,7,10],[5]]
```

**Note:**

- `0 <= len(big) <= 1000`
- `0 <= len(smalls[i]) <= 1000`
- The total number of characters in `smalls` will not exceed 100000.
- No duplicated strings in `smalls`.
- All characters are lowercase letters.

## Hints

- 从蛮力解法开始。运行时间是多少？
- 你能用trie吗?
- 一种解决方案是将较大字符串的每个后缀都插入trie。例如，如果单词是dogs，那么后缀应该是dogs、ogs、gs和s。这将如何帮助你解决该问题？其运行时间是多少？
- 或者，可以将每个较小的字符串插入到trie中。你将如何解决这个问题？时间复杂度是什么？

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def multiSearch(self, big: str, smalls: List[str]) -> List[List[int]]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<vector<int>> multiSearch(string big, vector<string>& smalls) {
        
    }
};
```
