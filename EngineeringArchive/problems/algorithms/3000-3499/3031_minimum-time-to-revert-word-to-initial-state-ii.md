---
id: "3031"
slug: "minimum-time-to-revert-word-to-initial-state-ii"
difficulty: "Hard"
category: "Algorithms"
tags: ["string","string-matching","hash-function","rolling-hash"]
ac_rate: 41.99364465321912
likes: 19
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-time-to-revert-word-to-initial-state-ii/"
leetcode_com_url: "https://leetcode.com/problems/minimum-time-to-revert-word-to-initial-state-ii/"
---

# 3031. 将单词恢复初始状态所需的最短时间 II / Minimum Time to Revert Word to Initial State II

## 中文题目

给你一个下标从 **0** 开始的字符串 `word` 和一个整数 `k` 。

在每一秒，你必须执行以下操作：

- 移除 `word` 的前 `k` 个字符。
- 在 `word` 的末尾添加 `k` 个任意字符。

**注意** 添加的字符不必和移除的字符相同。但是，必须在每一秒钟都执行 **两种** 操作。

返回将 `word` 恢复到其 **初始** 状态所需的 **最短** 时间（该时间必须大于零）。

**示例 1：**

```
输入：word = "abacaba", k = 3
输出：2
解释：
第 1 秒，移除 word 的前缀 "aba"，并在末尾添加 "bac" 。因此，word 变为 "cababac"。
第 2 秒，移除 word 的前缀 "cab"，并在末尾添加 "aba" 。因此，word 变为 "abacaba" 并恢复到始状态。
可以证明，2 秒是 word 恢复到其初始状态所需的最短时间。
```

**示例 2：**

```
输入：word = "abacaba", k = 4
输出：1
解释：
第 1 秒，移除 word 的前缀 "abac"，并在末尾添加 "caba" 。因此，word 变为 "abacaba" 并恢复到初始状态。
可以证明，1 秒是 word 恢复到其初始状态所需的最短时间。
```

**示例 3：**

```
输入：word = "abcbabcd", k = 2
输出：4
解释：
每一秒，我们都移除 word 的前 2 个字符，并在 word 末尾添加相同的字符。
4 秒后，word 变为 "abcbabcd" 并恢复到初始状态。
可以证明，4 秒是 word 恢复到其初始状态所需的最短时间。
```

**提示：**

- `1 <= word.length <= 106`
- `1 <= k <= word.length`
- `word`仅由小写英文字母组成。

## English Statement

You are given a **0-indexed** string `word` and an integer `k`.

At every second, you must perform the following operations:

- Remove the first `k` characters of `word`.
- Add any `k` characters to the end of `word`.

**Note** that you do not necessarily need to add the same characters that you removed. However, you must perform **both** operations at every second.

Return *the **minimum** time greater than zero required for* `word` *to revert to its **initial** state*.

**Example 1:**

```
Input: word = "abacaba", k = 3
Output: 2
Explanation: At the 1st second, we remove characters "aba" from the prefix of word, and add characters "bac" to the end of word. Thus, word becomes equal to "cababac".
At the 2nd second, we remove characters "cab" from the prefix of word, and add "aba" to the end of word. Thus, word becomes equal to "abacaba" and reverts to its initial state.
It can be shown that 2 seconds is the minimum time greater than zero required for word to revert to its initial state.
```

**Example 2:**

```
Input: word = "abacaba", k = 4
Output: 1
Explanation: At the 1st second, we remove characters "abac" from the prefix of word, and add characters "caba" to the end of word. Thus, word becomes equal to "abacaba" and reverts to its initial state.
It can be shown that 1 second is the minimum time greater than zero required for word to revert to its initial state.
```

**Example 3:**

```
Input: word = "abcbabcd", k = 2
Output: 4
Explanation: At every second, we will remove the first 2 characters of word, and add the same characters to the end of word.
After 4 seconds, word becomes equal to "abcbabcd" and reverts to its initial state.
It can be shown that 4 seconds is the minimum time greater than zero required for word to revert to its initial state.
```

**Constraints:**

- `1 <= word.length <= 106`
- `1 <= k <= word.length`
- `word` consists only of lowercase English letters.

## Hints

- Find the longest suffix which is also a prefix and whose length is a multiple of `K` in `O(N)`.
- Use Z-function.

## Similar Questions

- [最长快乐前缀](https://leetcode.cn/problems/longest-happy-prefix/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def minimumTimeToInitialState(self, word: str, k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minimumTimeToInitialState(string word, int k) {
        
    }
};
```
