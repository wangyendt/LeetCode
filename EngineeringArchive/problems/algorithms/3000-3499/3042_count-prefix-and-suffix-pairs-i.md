---
id: "3042"
slug: "count-prefix-and-suffix-pairs-i"
difficulty: "Easy"
category: "Algorithms"
tags: ["trie","array","string","string-matching","hash-function","rolling-hash"]
ac_rate: 70.9013325348106
likes: 11
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-prefix-and-suffix-pairs-i/"
leetcode_com_url: "https://leetcode.com/problems/count-prefix-and-suffix-pairs-i/"
---

# 3042. 统计前后缀下标对 I / Count Prefix and Suffix Pairs I

## 中文题目

给你一个下标从 **0** 开始的字符串数组 `words` 。

定义一个 **布尔** 函数 `isPrefixAndSuffix` ，它接受两个字符串参数 `str1` 和 `str2` ：

- 当 `str1` 同时是 `str2` 的前缀（prefix）和后缀（suffix）时，`isPrefixAndSuffix(str1, str2)` 返回 `true`，否则返回 `false`。

例如，`isPrefixAndSuffix("aba", "ababa")` 返回 `true`，因为 `"aba"` 既是 `"ababa"` 的前缀，也是 `"ababa"` 的后缀，但是 `isPrefixAndSuffix("abc", "abcd")` 返回`  false `。

以整数形式，返回满足 `i < j` 且 `isPrefixAndSuffix(words[i], words[j])` 为 `true` 的下标对 `(i, j)` 的 **数量** 。

**示例 1：**

```
输入：words = ["a","aba","ababa","aa"]
输出：4
解释：在本示例中，计数的下标对包括：
i = 0 且 j = 1 ，因为 isPrefixAndSuffix("a", "aba") 为 true 。
i = 0 且 j = 2 ，因为 isPrefixAndSuffix("a", "ababa") 为 true 。
i = 0 且 j = 3 ，因为 isPrefixAndSuffix("a", "aa") 为 true 。
i = 1 且 j = 2 ，因为 isPrefixAndSuffix("aba", "ababa") 为 true 。
因此，答案是 4 。
```

**示例 2：**

```
输入：words = ["pa","papa","ma","mama"]
输出：2
解释：在本示例中，计数的下标对包括：
i = 0 且 j = 1 ，因为 isPrefixAndSuffix("pa", "papa") 为 true 。
i = 2 且 j = 3 ，因为 isPrefixAndSuffix("ma", "mama") 为 true 。
因此，答案是 2 。
```

**示例 3：**

```
输入：words = ["abab","ab"]
输出：0
解释：在本示例中，唯一有效的下标对是 i = 0 且 j = 1 ，但是 isPrefixAndSuffix("abab", "ab") 为 false 。
因此，答案是 0 。
```

**提示：**

- `1 <= words.length <= 50`
- `1 <= words[i].length <= 10`
- `words[i]` 仅由小写英文字母组成。

## English Statement

You are given a **0-indexed** string array `words`.

Let's define a **boolean** function `isPrefixAndSuffix` that takes two strings, `str1` and `str2`:

- `isPrefixAndSuffix(str1, str2)` returns `true` if `str1` is **both** a prefix and a suffix of `str2`, and `false` otherwise.

For example, `isPrefixAndSuffix("aba", "ababa")` is `true` because `"aba"` is a prefix of `"ababa"` and also a suffix, but `isPrefixAndSuffix("abc", "abcd")` is `false`.

Return *an integer denoting the **number** of index pairs* `(i, j)` *such that* `i < j`*, and* `isPrefixAndSuffix(words[i], words[j])` *is* `true`*.*

**Example 1:**

```
Input: words = ["a","aba","ababa","aa"]
Output: 4
Explanation: In this example, the counted index pairs are:
i = 0 and j = 1 because isPrefixAndSuffix("a", "aba") is true.
i = 0 and j = 2 because isPrefixAndSuffix("a", "ababa") is true.
i = 0 and j = 3 because isPrefixAndSuffix("a", "aa") is true.
i = 1 and j = 2 because isPrefixAndSuffix("aba", "ababa") is true.
Therefore, the answer is 4.
```

**Example 2:**

```
Input: words = ["pa","papa","ma","mama"]
Output: 2
Explanation: In this example, the counted index pairs are:
i = 0 and j = 1 because isPrefixAndSuffix("pa", "papa") is true.
i = 2 and j = 3 because isPrefixAndSuffix("ma", "mama") is true.
Therefore, the answer is 2.  
```

**Example 3:**

```
Input: words = ["abab","ab"]
Output: 0
Explanation: In this example, the only valid index pair is i = 0 and j = 1, and isPrefixAndSuffix("abab", "ab") is false.
Therefore, the answer is 0.
```

**Constraints:**

- `1 <= words.length <= 50`
- `1 <= words[i].length <= 10`
- `words[i]` consists only of lowercase English letters.

## Hints

- Iterate through all index pairs `(i, j)`, such that `i < j`, and check `isPrefixAndSuffix(words[i], words[j])`.
- The answer is the total number of pairs where `isPrefixAndSuffix(words[i], words[j]) == true`.

## Similar Questions

- [实现 Trie (前缀树)](https://leetcode.cn/problems/implement-trie-prefix-tree/) (Medium)
- [添加与搜索单词 - 数据结构设计](https://leetcode.cn/problems/design-add-and-search-words-data-structure/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def countPrefixSuffixPairs(self, words: List[str]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int countPrefixSuffixPairs(vector<string>& words) {
        
    }
};
```
