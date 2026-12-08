---
id: "3093"
slug: "longest-common-suffix-queries"
difficulty: "Hard"
category: "Algorithms"
tags: ["trie","array","string"]
ac_rate: 45.896762228575845
likes: 31
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/longest-common-suffix-queries/"
leetcode_com_url: "https://leetcode.com/problems/longest-common-suffix-queries/"
---

# 3093. 最长公共后缀查询 / Longest Common Suffix Queries

## 中文题目

给你两个字符串数组 `wordsContainer` 和 `wordsQuery` 。

对于每个 `wordsQuery[i]` ，你需要从 `wordsContainer` 中找到一个与 `wordsQuery[i]` 有 **最长公共后缀** 的字符串。如果 `wordsContainer` 中有两个或者更多字符串有最长公共后缀，那么答案为长度 **最短** 的。如果有超过两个字符串有 **相同** 最短长度，那么答案为它们在 `wordsContainer` 中出现 **更早** 的一个。

请你返回一个整数数组 `ans` ，其中 `ans[i]`是 `wordsContainer`中与 `wordsQuery[i]` 有 **最长公共后缀** 字符串的下标。

**示例 1：**

**输入：**wordsContainer = \["abcd","bcd","xbcd"\], wordsQuery = \["cd","bcd","xyz"\]

**输出：**\[1,1,1\]

**解释：**

我们分别来看每一个 `wordsQuery[i]` ：

- 对于 `wordsQuery[0] = "cd"` ，`wordsContainer` 中有最长公共后缀 `"cd"` 的字符串下标分别为 0 ，1 和 2 。这些字符串中，答案是下标为 1 的字符串，因为它的长度为 3 ，是最短的字符串。
- 对于 `wordsQuery[1] = "bcd"` ，`wordsContainer` 中有最长公共后缀 `"bcd"` 的字符串下标分别为 0 ，1 和 2 。这些字符串中，答案是下标为 1 的字符串，因为它的长度为 3 ，是最短的字符串。
- 对于 `wordsQuery[2] = "xyz"` ，`wordsContainer` 中没有字符串跟它有公共后缀，所以最长公共后缀为 `""` ，下标为 0 ，1 和 2 的字符串都得到这一公共后缀。这些字符串中， 答案是下标为 1 的字符串，因为它的长度为 3 ，是最短的字符串。

**示例 2：**

**输入：**wordsContainer = \["abcdefgh","poiuygh","ghghgh"\], wordsQuery = \["gh","acbfgh","acbfegh"\]

**输出：**\[2,0,2\]

**解释：**

我们分别来看每一个 `wordsQuery[i]` ：

- 对于 `wordsQuery[0] = "gh"` ，`wordsContainer` 中有最长公共后缀 `"gh"` 的字符串下标分别为 0 ，1 和 2 。这些字符串中，答案是下标为 2 的字符串，因为它的长度为 6 ，是最短的字符串。
- 对于 `wordsQuery[1] = "acbfgh"` ，只有下标为 0 的字符串有最长公共后缀 `"fgh"` 。所以尽管下标为 2 的字符串是最短的字符串，但答案是 0 。
- 对于 `wordsQuery[2] = "acbfegh"` ，`wordsContainer` 中有最长公共后缀 `"gh"` 的字符串下标分别为 0 ，1 和 2 。这些字符串中，答案是下标为 2 的字符串，因为它的长度为 6 ，是最短的字符串。

**提示：**

- `1 <= wordsContainer.length, wordsQuery.length <= 104`
- `1 <= wordsContainer[i].length <= 5 * 103`
- `1 <= wordsQuery[i].length <= 5 * 103`
- `wordsContainer[i]` 只包含小写英文字母。
- `wordsQuery[i]` 只包含小写英文字母。
- `wordsContainer[i].length` 的和至多为 `5 * 105` 。
- `wordsQuery[i].length` 的和至多为 `5 * 105` 。

## English Statement

You are given two arrays of strings `wordsContainer` and `wordsQuery`.

For each `wordsQuery[i]`, you need to find a string from `wordsContainer` that has the **longest common suffix** with `wordsQuery[i]`. If there are two or more strings in `wordsContainer` that share the longest common suffix, find the string that is the **smallest** in length. If there are two or more such strings that have the **same** smallest length, find the one that occurred **earlier** in `wordsContainer`.

Return *an array of integers* `ans`*, where* `ans[i]` *is the index of the string in* `wordsContainer` *that has the **longest common suffix** with* `wordsQuery[i]`*.*

**Example 1:**

**Input:** wordsContainer = \["abcd","bcd","xbcd"\], wordsQuery = \["cd","bcd","xyz"\]

**Output:** \[1,1,1\]

**Explanation:**

Let's look at each `wordsQuery[i]` separately:

- For `wordsQuery[0] = "cd"`, strings from `wordsContainer` that share the longest common suffix `"cd"` are at indices 0, 1, and 2. Among these, the answer is the string at index 1 because it has the shortest length of 3.
- For `wordsQuery[1] = "bcd"`, strings from `wordsContainer` that share the longest common suffix `"bcd"` are at indices 0, 1, and 2. Among these, the answer is the string at index 1 because it has the shortest length of 3.
- For `wordsQuery[2] = "xyz"`, there is no string from `wordsContainer` that shares a common suffix. Hence the longest common suffix is `""`, that is shared with strings at index 0, 1, and 2. Among these, the answer is the string at index 1 because it has the shortest length of 3.

**Example 2:**

**Input:** wordsContainer = \["abcdefgh","poiuygh","ghghgh"\], wordsQuery = \["gh","acbfgh","acbfegh"\]

**Output:** \[2,0,2\]

**Explanation:**

Let's look at each `wordsQuery[i]` separately:

- For `wordsQuery[0] = "gh"`, strings from `wordsContainer` that share the longest common suffix `"gh"` are at indices 0, 1, and 2. Among these, the answer is the string at index 2 because it has the shortest length of 6.
- For `wordsQuery[1] = "acbfgh"`, only the string at index 0 shares the longest common suffix `"fgh"`. Hence it is the answer, even though the string at index 2 is shorter.
- For `wordsQuery[2] = "acbfegh"`, strings from `wordsContainer` that share the longest common suffix `"gh"` are at indices 0, 1, and 2. Among these, the answer is the string at index 2 because it has the shortest length of 6.

**Constraints:**

- `1 <= wordsContainer.length, wordsQuery.length <= 104`
- `1 <= wordsContainer[i].length <= 5 * 103`
- `1 <= wordsQuery[i].length <= 5 * 103`
- `wordsContainer[i]` consists only of lowercase English letters.
- `wordsQuery[i]` consists only of lowercase English letters.
- Sum of `wordsContainer[i].length` is at most `5 * 105`.
- Sum of `wordsQuery[i].length` is at most `5 * 105`.

## Hints

- If we reverse the strings, the problem changes to finding the longest common prefix.
- Build a Trie, each node is a letter and only saves the best word’s index in each node, based on the criteria.

## Similar Questions

- [最长公共前缀](https://leetcode.cn/problems/longest-common-prefix/) (Easy)
- [最长公共前缀的长度](https://leetcode.cn/problems/find-the-length-of-the-longest-common-prefix/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def stringIndices(self, wordsContainer: List[str], wordsQuery: List[str]) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> stringIndices(vector<string>& wordsContainer, vector<string>& wordsQuery) {
        
    }
};
```
