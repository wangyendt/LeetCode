---
id: "2273"
slug: "find-resultant-array-after-removing-anagrams"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","hash-table","string","sorting"]
ac_rate: 67.88563013866732
likes: 50
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/find-resultant-array-after-removing-anagrams/"
leetcode_com_url: "https://leetcode.com/problems/find-resultant-array-after-removing-anagrams/"
---

# 2273. 移除字母异位词后的结果数组 / Find Resultant Array After Removing Anagrams

## 中文题目

给你一个下标从 **0** 开始的字符串数组 `words` ，其中 `words[i]` 由小写英文字符组成。

在一步操作中，需要选出任一下标 `i` ，从 `words` 中 **删除** `words[i]` 。其中下标 `i` 需要同时满足下述两个条件：

1. `0 < i < words.length`
2. `words[i - 1]` 和 `words[i]` 是 **字母异位词** 。

只要可以选出满足条件的下标，就一直执行这个操作。

在执行所有操作后，返回 `words` 。可以证明，按任意顺序为每步操作选择下标都会得到相同的结果。

**字母异位词** 是由重新排列源单词的字母得到的一个新单词，所有源单词中的字母通常恰好只用一次。例如，`"dacb"` 是 `"abdc"` 的一个字母异位词。

**示例 1：**

```
输入：words = ["abba","baba","bbaa","cd","cd"]
输出：["abba","cd"]
解释：
获取结果数组的方法之一是执行下述步骤：
- 由于 words[2] = "bbaa" 和 words[1] = "baba" 是字母异位词，选择下标 2 并删除 words[2] 。
  现在 words = ["abba","baba","cd","cd"] 。
- 由于 words[1] = "baba" 和 words[0] = "abba" 是字母异位词，选择下标 1 并删除 words[1] 。
  现在 words = ["abba","cd","cd"] 。
- 由于 words[2] = "cd" 和 words[1] = "cd" 是字母异位词，选择下标 2 并删除 words[2] 。
  现在 words = ["abba","cd"] 。
无法再执行任何操作，所以 ["abba","cd"] 是最终答案。
```

**示例 2：**

```
输入：words = ["a","b","c","d","e"]
输出：["a","b","c","d","e"]
解释：
words 中不存在互为字母异位词的两个相邻字符串，所以无需执行任何操作。
```

**提示：**

- `1 <= words.length <= 100`
- `1 <= words[i].length <= 10`
- `words[i]` 由小写英文字母组成

## English Statement

You are given a **0-indexed** string array `words`, where `words[i]` consists of lowercase English letters.

In one operation, select any index `i` such that `0 < i < words.length` and `words[i - 1]` and `words[i]` are **anagrams**, and **delete** `words[i]` from `words`. Keep performing this operation as long as you can select an index that satisfies the conditions.

Return `words` *after performing all operations*. It can be shown that selecting the indices for each operation in **any** arbitrary order will lead to the same result.

An **Anagram** is a word or phrase formed by rearranging the letters of a different word or phrase using all the original letters exactly once. For example, `"dacb"` is an anagram of `"abdc"`.

**Example 1:**

```
Input: words = ["abba","baba","bbaa","cd","cd"]
Output: ["abba","cd"]
Explanation:
One of the ways we can obtain the resultant array is by using the following operations:
- Since words[2] = "bbaa" and words[1] = "baba" are anagrams, we choose index 2 and delete words[2].
  Now words = ["abba","baba","cd","cd"].
- Since words[1] = "baba" and words[0] = "abba" are anagrams, we choose index 1 and delete words[1].
  Now words = ["abba","cd","cd"].
- Since words[2] = "cd" and words[1] = "cd" are anagrams, we choose index 2 and delete words[2].
  Now words = ["abba","cd"].
We can no longer perform any operations, so ["abba","cd"] is the final answer.
```

**Example 2:**

```
Input: words = ["a","b","c","d","e"]
Output: ["a","b","c","d","e"]
Explanation:
No two adjacent strings in words are anagrams of each other, so no operations are performed.
```

**Constraints:**

- `1 <= words.length <= 100`
- `1 <= words[i].length <= 10`
- `words[i]` consists of lowercase English letters.

## Hints

- Instead of removing each repeating anagram, try to find all the strings in words which will not be present in the final answer.
- For every index i, find the largest index j < i such that words\[j\] will be present in the final answer.
- Check if words\[i\] and words\[j\] are anagrams. If they are, then it can be confirmed that words\[i\] will not be present in the final answer.

## Similar Questions

- [字母异位词分组](https://leetcode.cn/problems/group-anagrams/) (Medium)
- [有效的字母异位词](https://leetcode.cn/problems/valid-anagram/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def removeAnagrams(self, words: List[str]) -> List[str]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<string> removeAnagrams(vector<string>& words) {
        
    }
};
```
