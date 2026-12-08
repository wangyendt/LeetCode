---
id: "2744"
slug: "find-maximum-number-of-string-pairs"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","hash-table","string","simulation"]
ac_rate: 85.43950361944157
likes: 52
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/find-maximum-number-of-string-pairs/"
leetcode_com_url: "https://leetcode.com/problems/find-maximum-number-of-string-pairs/"
---

# 2744. 最大字符串配对数目 / Find Maximum Number of String Pairs

## 中文题目

给你一个下标从 **0** 开始的数组 `words` ，数组中包含 **互不相同** 的字符串。

如果字符串 `words[i]` 与字符串 `words[j]` 满足以下条件，我们称它们可以匹配：

- 字符串 `words[i]` 等于 `words[j]` 的反转字符串。
- `0 <= i < j < words.length`

请你返回数组 `words` 中的 **最大** 匹配数目。

注意，每个字符串最多匹配一次。

**示例 1：**

```
输入：words = ["cd","ac","dc","ca","zz"]
输出：2
解释：在此示例中，我们可以通过以下方式匹配 2 对字符串：
- 我们将第 0 个字符串与第 2 个字符串匹配，因为 word[0] 的反转字符串是 "dc" 并且等于 words[2]。
- 我们将第 1 个字符串与第 3 个字符串匹配，因为 word[1] 的反转字符串是 "ca" 并且等于 words[3]。
可以证明最多匹配数目是 2 。
```

**示例 2：**

```
输入：words = ["ab","ba","cc"]
输出：1
解释：在此示例中，我们可以通过以下方式匹配 1 对字符串：
- 我们将第 0 个字符串与第 1 个字符串匹配，因为 words[1] 的反转字符串 "ab" 与 words[0] 相等。
可以证明最多匹配数目是 1 。
```

**示例 3：**

```
输入：words = ["aa","ab"]
输出：0
解释：这个例子中，无法匹配任何字符串。
```

**提示：**

- `1 <= words.length <= 50`
- `words[i].length == 2`
- `words` 包含的字符串互不相同。
- `words[i]` 只包含小写英文字母。

## English Statement

You are given a **0-indexed** array `words` consisting of **distinct** strings.

The string `words[i]` can be paired with the string `words[j]` if:

- The string `words[i]` is equal to the reversed string of `words[j]`.
- `0 <= i < j < words.length`.

Return *the **maximum** number of pairs that can be formed from the array* `words`*.*

Note that each string can belong in **at most one** pair.

**Example 1:**

```
Input: words = ["cd","ac","dc","ca","zz"]
Output: 2
Explanation: In this example, we can form 2 pair of strings in the following way:
- We pair the 0th string with the 2nd string, as the reversed string of word[0] is "dc" and is equal to words[2].
- We pair the 1st string with the 3rd string, as the reversed string of word[1] is "ca" and is equal to words[3].
It can be proven that 2 is the maximum number of pairs that can be formed.
```

**Example 2:**

```
Input: words = ["ab","ba","cc"]
Output: 1
Explanation: In this example, we can form 1 pair of strings in the following way:
- We pair the 0th string with the 1st string, as the reversed string of words[1] is "ab" and is equal to words[0].
It can be proven that 1 is the maximum number of pairs that can be formed.
```

**Example 3:**

```
Input: words = ["aa","ab"]
Output: 0
Explanation: In this example, we are unable to form any pair of strings.
```

**Constraints:**

- `1 <= words.length <= 50`
- `words[i].length == 2`
- `words` consists of distinct strings.
- `words[i]` contains only lowercase English letters.

## Hints

- Notice that array words consist of distinct strings.
- Iterate over all indices (i, j) and check if they can be paired.

## Similar Questions

- [移位字符串分组](https://leetcode.cn/problems/group-shifted-strings/) (Medium)
- [回文对](https://leetcode.cn/problems/palindrome-pairs/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def maximumNumberOfStringPairs(self, words: List[str]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maximumNumberOfStringPairs(vector<string>& words) {
        
    }
};
```
