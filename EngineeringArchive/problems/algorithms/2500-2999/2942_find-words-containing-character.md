---
id: "2942"
slug: "find-words-containing-character"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","string"]
ac_rate: 87.97646770437554
likes: 20
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-words-containing-character/"
leetcode_com_url: "https://leetcode.com/problems/find-words-containing-character/"
---

# 2942. 查找包含给定字符的单词 / Find Words Containing Character

## 中文题目

给你一个下标从 **0** 开始的字符串数组 `words` 和一个字符 `x` 。

请你返回一个 **下标数组** ，表示下标在数组中对应的单词包含字符 `x` 。

**注意** ，返回的数组可以是 **任意** 顺序。

**示例 1：**

```
输入：words = ["leet","code"], x = "e"
输出：[0,1]
解释："e" 在两个单词中都出现了："leet" 和 "code" 。所以我们返回下标 0 和 1 。
```

**示例 2：**

```
输入：words = ["abc","bcd","aaaa","cbc"], x = "a"
输出：[0,2]
解释："a" 在 "abc" 和 "aaaa" 中出现了，所以我们返回下标 0 和 2 。
```

**示例 3：**

```
输入：words = ["abc","bcd","aaaa","cbc"], x = "z"
输出：[]
解释："z" 没有在任何单词中出现。所以我们返回空数组。
```

**提示：**

- `1 <= words.length <= 50`
- `1 <= words[i].length <= 50`
- `x` 是一个小写英文字母。
- `words[i]` 只包含小写英文字母。

## English Statement

You are given a **0-indexed** array of strings `words` and a character `x`.

Return *an **array of indices** representing the words that contain the character* `x`.

**Note** that the returned array may be in **any** order.

**Example 1:**

```
Input: words = ["leet","code"], x = "e"
Output: [0,1]
Explanation: "e" occurs in both words: "leet", and "code". Hence, we return indices 0 and 1.
```

**Example 2:**

```
Input: words = ["abc","bcd","aaaa","cbc"], x = "a"
Output: [0,2]
Explanation: "a" occurs in "abc", and "aaaa". Hence, we return indices 0 and 2.
```

**Example 3:**

```
Input: words = ["abc","bcd","aaaa","cbc"], x = "z"
Output: []
Explanation: "z" does not occur in any of the words. Hence, we return an empty array.
```

**Constraints:**

- `1 <= words.length <= 50`
- `1 <= words[i].length <= 50`
- `x` is a lowercase English letter.
- `words[i]` consists only of lowercase English letters.

## Hints

- Use two nested loops.

## Similar Questions

- [找出数组排序后的目标下标](https://leetcode.cn/problems/find-target-indices-after-sorting-array/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def findWordsContaining(self, words: List[str], x: str) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> findWordsContaining(vector<string>& words, char x) {
        
    }
};
```
