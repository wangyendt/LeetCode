---
id: "3403"
slug: "find-the-lexicographically-largest-string-from-the-box-i"
difficulty: "Medium"
category: "Algorithms"
tags: ["two-pointers","string","enumeration"]
ac_rate: 42.45292725589052
likes: 36
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-the-lexicographically-largest-string-from-the-box-i/"
leetcode_com_url: "https://leetcode.com/problems/find-the-lexicographically-largest-string-from-the-box-i/"
---

# 3403. 从盒子中找出字典序最大的字符串 I / Find the Lexicographically Largest String From the Box I

## 中文题目

给你一个字符串 `word` 和一个整数 `numFriends`。

Alice 正在为她的 `numFriends` 位朋友组织一个游戏。游戏分为多个回合，在每一回合中：

- `word` 被分割成 `numFriends` 个 **非空** 字符串，且该分割方式与之前的任意回合所采用的都 **不完全相同** 。
- 所有分割出的字符串都会被放入一个盒子中。

在所有回合结束后，找出盒子中 字典序最大的 字符串。

**示例 1：**

**输入:** word = "dbca", numFriends = 2

**输出:** "dbc"

**解释:**

所有可能的分割方式为：

- `"d"` 和 `"bca"`。
- `"db"` 和 `"ca"`。
- `"dbc"` 和 `"a"`。

**示例 2：**

**输入:** word = "gggg", numFriends = 4

**输出:** "g"

**解释:**

唯一可能的分割方式为：`"g"`, `"g"`, `"g"`, 和 `"g"`。

**提示:**

- `1 <= word.length <= 5 * 103`
- `word` 仅由小写英文字母组成。
- `1 <= numFriends <= word.length`

## English Statement

You are given a string `word`, and an integer `numFriends`.

Alice is organizing a game for her `numFriends` friends. There are multiple rounds in the game, where in each round:

- `word` is split into `numFriends` **non-empty** strings, such that no previous round has had the **exact** same split.
- All the split words are put into a box.

Find the lexicographically largest string from the box after all the rounds are finished.

**Example 1:**

**Input:** word = "dbca", numFriends = 2

**Output:** "dbc"

**Explanation:**

All possible splits are:

- `"d"` and `"bca"`.
- `"db"` and `"ca"`.
- `"dbc"` and `"a"`.

**Example 2:**

**Input:** word = "gggg", numFriends = 4

**Output:** "g"

**Explanation:**

The only possible split is: `"g"`, `"g"`, `"g"`, and `"g"`.

**Constraints:**

- `1 <= word.length <= 5 * 103`
- `word` consists only of lowercase English letters.
- `1 <= numFriends <= word.length`

## Hints

- Find lexicographically largest substring of size `n - numFriends + 1` or less starting at every index.

## Similar Questions

- [按字典序排在最后的子串](https://leetcode.cn/problems/last-substring-in-lexicographical-order/) (Hard)
- [构建字典序最大的可行序列](https://leetcode.cn/problems/construct-the-lexicographically-largest-valid-sequence/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def answerString(self, word: str, numFriends: int) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string answerString(string word, int numFriends) {
        
    }
};
```
