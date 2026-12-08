---
id: "3076"
slug: "shortest-uncommon-substring-in-an-array"
difficulty: "Medium"
category: "Algorithms"
tags: ["trie","array","hash-table","string"]
ac_rate: 51.304910489611046
likes: 9
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/shortest-uncommon-substring-in-an-array/"
leetcode_com_url: "https://leetcode.com/problems/shortest-uncommon-substring-in-an-array/"
---

# 3076. 数组中的最短非公共子字符串 / Shortest Uncommon Substring in an Array

## 中文题目

给你一个数组 `arr` ，数组中有 `n` 个 **非空** 字符串。

请你求出一个长度为 `n` 的字符串数组 `answer` ，满足：

- `answer[i]` 是 `arr[i]` **最短** 的子字符串，且它不是 `arr` 中其他任何字符串的子字符串。如果有多个这样的子字符串存在，`answer[i]` 应该是它们中字典序最小的一个。如果不存在这样的子字符串，`answer[i]` 为空字符串。

请你返回数组 `answer` 。

**示例 1：**

```
输入：arr = ["cab","ad","bad","c"]
输出：["ab","","ba",""]
解释：求解过程如下：
- 对于字符串 "cab" ，最短没有在其他字符串中出现过的子字符串是 "ca" 或者 "ab" ，我们选择字典序更小的子字符串，也就是 "ab" 。
- 对于字符串 "ad" ，不存在没有在其他字符串中出现过的子字符串。
- 对于字符串 "bad" ，最短没有在其他字符串中出现过的子字符串是 "ba" 。
- 对于字符串 "c" ，不存在没有在其他字符串中出现过的子字符串。
```

**示例 2：**

```
输入：arr = ["abc","bcd","abcd"]
输出：["","","abcd"]
解释：求解过程如下：
- 对于字符串 "abc" ，不存在没有在其他字符串中出现过的子字符串。
- 对于字符串 "bcd" ，不存在没有在其他字符串中出现过的子字符串。
- 对于字符串 "abcd" ，最短没有在其他字符串中出现过的子字符串是 "abcd" 。
```

**提示：**

- `n == arr.length`
- `2 <= n <= 100`
- `1 <= arr[i].length <= 20`
- `arr[i]` 只包含小写英文字母。

## English Statement

You are given an array `arr` of size `n` consisting of **non-empty** strings.

Find a string array `answer` of size `n` such that:

- `answer[i]` is the **shortest** substring of `arr[i]` that does **not** occur as a substring in any other string in `arr`. If multiple such substrings exist, `answer[i]` should be the lexicographically smallest. And if no such substring exists, `answer[i]` should be an empty string.

Return *the array* `answer`.

**Example 1:**

```
Input: arr = ["cab","ad","bad","c"]
Output: ["ab","","ba",""]
Explanation: We have the following:
- For the string "cab", the shortest substring that does not occur in any other string is either "ca" or "ab", we choose the lexicographically smaller substring, which is "ab".
- For the string "ad", there is no substring that does not occur in any other string.
- For the string "bad", the shortest substring that does not occur in any other string is "ba".
- For the string "c", there is no substring that does not occur in any other string.
```

**Example 2:**

```
Input: arr = ["abc","bcd","abcd"]
Output: ["","","abcd"]
Explanation: We have the following:
- For the string "abc", there is no substring that does not occur in any other string.
- For the string "bcd", there is no substring that does not occur in any other string.
- For the string "abcd", the shortest substring that does not occur in any other string is "abcd".
```

**Constraints:**

- `n == arr.length`
- `2 <= n <= 100`
- `1 <= arr[i].length <= 20`
- `arr[i]` consists only of lowercase English letters.

## Hints

- Try a brute force solution where you check every substring.
- Use a Hash map to keep track of the substrings.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def shortestSubstrings(self, arr: List[str]) -> List[str]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<string> shortestSubstrings(vector<string>& arr) {
        
    }
};
```
