---
id: "3839"
slug: "number-of-prefix-connected-groups"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","hash-table","string","counting"]
ac_rate: 67.15328467153284
likes: 3
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/number-of-prefix-connected-groups/"
leetcode_com_url: "https://leetcode.com/problems/number-of-prefix-connected-groups/"
---

# 3839. 前缀连接组的数目 / Number of Prefix Connected Groups

## 中文题目

给你一个字符串数组 `words` 和一个整数 `k`。

如果两个位于 **不同下标** 的单词 `a` 和 `b` 满足 `a[0..k-1] == b[0..k-1]`，则称它们是 **前缀连接的**。

一个 **连接组** 是指一组单词，其中每对单词都是前缀连接的。

返回从给定的单词中形成包含 **至少** 两个单词的 **连接组数目** 。

**注意：**

- 长度小于 `k` 的单词不能加入任何组，应被忽略。
- 重复的字符串被视为不同的单词。
- 字符串的 **前缀** 是指从字符串开头开始并延伸到其中任意位置的子字符串。

**示例 1：**

**输入：** words = \["apple","apply","banana","bandit"\], k = 2

**输出：** 2

**解释：**

共享相同前 `k = 2` 个字母的单词被分为一组：

- `words[0] = "apple"` 和 `words[1] = "apply"` 共享前缀 `"ap"`。
- `words[2] = "banana"` 和 `words[3] = "bandit"` 共享前缀 `"ba"`。

因此，共有 2 个连接组，每个组至少包含两个单词。

**示例 2：**

**输入：** words = \["car","cat","cartoon"\], k = 3

**输出：** 1

**解释：**

根据长度为 `k = 3` 的前缀对单词进行评估：

- `words[0] = "car"` 和 `words[2] = "cartoon"` 共享前缀 `"car"`。
- `words[1] = "cat"` 不与任何其他单词共享长度为 3 的前缀。

因此，共有 1 个连接组。

**示例 3：**

**输入：** words = \["bat","dog","dog","doggy","bat"\], k = 3

**输出：** 2

**解释：**

根据长度为 `k = 3` 的前缀对单词进行评估：

- `words[0] = "bat"` 和 `words[4] = "bat"` 形成一个组。
- `words[1] = "dog"`，`words[2] = "dog"` 和 `words[3] = "doggy"` 共享前缀 `"dog"`。

因此，共有 2 个连接组，每个组至少包含两个单词。

**提示：**

- `1 <= words.length <= 5000`
- `1 <= words[i].length <= 100`
- `1 <= k <= 100`
- `words` 中的所有字符串均由小写英文字母组成。

## English Statement

You are given an array of strings `words` and an integer `k`.

Two words `a` and `b` at **distinct indices** are **prefix-connected** if `a[0..k-1] == b[0..k-1]`.

A **connected group** is a set of words such that each pair of words is prefix-connected.

Return the **number of connected groups** that contain **at least** two words, formed from the given words.

**Note:**

- Words with length less than `k` cannot join any group and are ignored.
- Duplicate strings are treated as separate words.

**Example 1:**

**Input:** words = \["apple","apply","banana","bandit"\], k = 2

**Output:** 2

**Explanation:**

Words sharing the same first `k = 2` letters are grouped together:

- `words[0] = "apple"` and `words[1] = "apply"` share prefix `"ap"`.
- `words[2] = "banana"` and `words[3] = "bandit"` share prefix `"ba"`.

Thus, there are 2 connected groups, each containing at least two words.

**Example 2:**

**Input:** words = \["car","cat","cartoon"\], k = 3

**Output:** 1

**Explanation:**

Words are evaluated for a prefix of length `k = 3`:

- `words[0] = "car"` and `words[2] = "cartoon"` share prefix `"car"`.
- `words[1] = "cat"` does not share a 3-length prefix with any other word.

Thus, there is 1 connected group.

**Example 3:**

**Input:** words = \["bat","dog","dog","doggy","bat"\], k = 3

**Output:** 2

**Explanation:**

Words are evaluated for a prefix of length `k = 3`:

- `words[0] = "bat"` and `words[4] = "bat"` form a group.
- `words[1] = "dog"`, `words[2] = "dog"` and `words[3] = "doggy"` share prefix `"dog"`.

Thus, there are 2 connected groups, each containing at least two words.

**Constraints:**

- `1 <= words.length <= 5000`
- `1 <= words[i].length <= 100`
- `1 <= k <= 100`
- All strings in `words` consist of lowercase English letters.

## Hints

- Filter out words with length < `k`; they can never participate in any valid group.
- Two words are connected exactly when their first `k` characters are identical; this reduces the problem to grouping by prefix.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def prefixConnected(self, words: List[str], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int prefixConnected(vector<string>& words, int k) {
        
    }
};
```
