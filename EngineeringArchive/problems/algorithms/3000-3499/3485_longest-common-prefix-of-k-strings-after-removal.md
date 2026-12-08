---
id: "3485"
slug: "longest-common-prefix-of-k-strings-after-removal"
difficulty: "Hard"
category: "Algorithms"
tags: ["trie","array","string"]
ac_rate: 42.11174009352695
likes: 9
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/longest-common-prefix-of-k-strings-after-removal/"
leetcode_com_url: "https://leetcode.com/problems/longest-common-prefix-of-k-strings-after-removal/"
---

# 3485. 删除元素后 K 个字符串的最长公共前缀 / Longest Common Prefix of K Strings After Removal

## 中文题目

给你一个字符串数组 `words` 和一个整数 `k`。

对于范围 `[0, words.length - 1]` 中的每个下标 `i`，在移除第 `i` 个元素后的剩余数组中，找到任意 `k` 个字符串（`k` 个下标 **互不相同**）的 **最长公共前缀** 的 **长度**。

返回一个数组 `answer`，其中 `answer[i]` 是 `i` 个元素的答案。如果移除第 `i` 个元素后，数组中的字符串少于 `k` 个，`answer[i]` 为 0。

一个字符串的 **前缀** 是一个从字符串的开头开始并延伸到字符串内任何位置的子字符串。

一个 **子字符串** 是字符串中一段连续的字符序列。

**示例 1：**

**输入：** words = \["jump","run","run","jump","run"\], k = 2

**输出：** \[3,4,4,3,4\]

**解释：**

- 移除下标 0 处的元素 `"jump"` ：

  - `words` 变为： `["run", "run", "jump", "run"]`。 `"run"` 出现了 3 次。选择任意两个得到的最长公共前缀是 `"run"` （长度为 3）。
- 移除下标 1 处的元素 `"run"` ：

  - `words` 变为： `["jump", "run", "jump", "run"]`。 `"jump"` 出现了 2 次。选择这两个得到的最长公共前缀是 `"jump"` （长度为 4）。
- 移除下标 2 处的元素 `"run"` ：

  - `words` 变为： `["jump", "run", "jump", "run"]`。 `"jump"` 出现了 2 次。选择这两个得到的最长公共前缀是 `"jump"` （长度为 4）。
- 移除下标 3 处的元素 `"jump"` ：

  - `words` 变为： `["jump", "run", "run", "run"]`。 `"run"` 出现了 3 次。选择任意两个得到的最长公共前缀是 `"run"` （长度为 3）。
- 移除下标 4 处的元素 `"run"` ：

  - `words` 变为： `["jump", "run", "run", "jump"]`。 `"jump"` 出现了 2 次。选择这两个得到的最长公共前缀是 `"jump"` （长度为 4）。

**示例 2：**

**输入：** words = \["dog","racer","car"\], k = 2

**输出：** \[0,0,0\]

**解释：**

- 移除任何元素的结果都是 0。

**提示：**

- `1 <= k <= words.length <= 105`
- `1 <= words[i].length <= 104`
- `words[i]` 由小写英文字母组成。
- `words[i].length` 的总和小于等于 `105`。

## English Statement

You are given an array of strings `words` and an integer `k`.

For each index `i` in the range `[0, words.length - 1]`, find the **length** of the **longest common prefix** among any `k` strings (selected at **distinct indices**) from the remaining array after removing the `ith` element.

Return an array `answer`, where `answer[i]` is the answer for `ith` element. If removing the `ith` element leaves the array with fewer than `k` strings, `answer[i]` is 0.

**Example 1:**

**Input:** words = \["jump","run","run","jump","run"\], k = 2

**Output:** \[3,4,4,3,4\]

**Explanation:**

- Removing index 0 (`"jump"`):

  - `words` becomes: `["run", "run", "jump", "run"]`. `"run"` occurs 3 times. Choosing any two gives the longest common prefix `"run"` (length 3).
- Removing index 1 (`"run"`):

  - `words` becomes: `["jump", "run", "jump", "run"]`. `"jump"` occurs twice. Choosing these two gives the longest common prefix `"jump"` (length 4).
- Removing index 2 (`"run"`):

  - `words` becomes: `["jump", "run", "jump", "run"]`. `"jump"` occurs twice. Choosing these two gives the longest common prefix `"jump"` (length 4).
- Removing index 3 (`"jump"`):

  - `words` becomes: `["jump", "run", "run", "run"]`. `"run"` occurs 3 times. Choosing any two gives the longest common prefix `"run"` (length 3).
- Removing index 4 ("run"):

  - `words` becomes: `["jump", "run", "run", "jump"]`. `"jump"` occurs twice. Choosing these two gives the longest common prefix `"jump"` (length 4).

**Example 2:**

**Input:** words = \["dog","racer","car"\], k = 2

**Output:** \[0,0,0\]

**Explanation:**

- Removing any index results in an answer of 0.

**Constraints:**

- `1 <= k <= words.length <= 105`
- `1 <= words[i].length <= 104`
- `words[i]` consists of lowercase English letters.
- The sum of `words[i].length` is smaller than or equal `105`.

## Hints

- Use a trie to store all the strings initially.
- For each node in the trie, maintain the count of paths ending there.
- For each `arr[i]`, remove it from the trie and update the counts.
- During evaluation, find the innermost node with at least `k` paths ending there.
- Use a multiset or similar structure to handle updates efficiently.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def longestCommonPrefix(self, words: List[str], k: int) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> longestCommonPrefix(vector<string>& words, int k) {
        
    }
};
```
