---
id: "2559"
slug: "count-vowel-strings-in-ranges"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","string","prefix-sum"]
ac_rate: 68.33275136761942
likes: 102
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/count-vowel-strings-in-ranges/"
leetcode_com_url: "https://leetcode.com/problems/count-vowel-strings-in-ranges/"
---

# 2559. 统计范围内的元音字符串数 / Count Vowel Strings in Ranges

## 中文题目

给你一个下标从 **0** 开始的字符串数组 `words` 以及一个二维整数数组 `queries` 。

每个查询 `queries[i] = [li, ri]` 会要求我们统计在 `words` 中下标在 `li` 到 `ri` 范围内（**包含** 这两个值）并且以元音开头和结尾的字符串的数目。

返回一个整数数组，其中数组的第 `i` 个元素对应第 `i` 个查询的答案。

**注意：**元音字母是 `'a'`、`'e'`、`'i'`、`'o'` 和 `'u'` 。

**示例 1：**

```
输入：words = ["aba","bcb","ece","aa","e"], queries = [[0,2],[1,4],[1,1]]
输出：[2,3,0]
解释：以元音开头和结尾的字符串是 "aba"、"ece"、"aa" 和 "e" 。
查询 [0,2] 结果为 2（字符串 "aba" 和 "ece"）。
查询 [1,4] 结果为 3（字符串 "ece"、"aa"、"e"）。
查询 [1,1] 结果为 0 。
返回结果 [2,3,0] 。
```

**示例 2：**

```
输入：words = ["a","e","i"], queries = [[0,2],[0,1],[2,2]]
输出：[3,2,1]
解释：每个字符串都满足这一条件，所以返回 [3,2,1] 。
```

**提示：**

- `1 <= words.length <= 105`
- `1 <= words[i].length <= 40`
- `words[i]` 仅由小写英文字母组成
- `sum(words[i].length) <= 3 * 105`
- `1 <= queries.length <= 105`
- `0 <= queries[j][0] <= queries[j][1] < words.length`

## English Statement

You are given a **0-indexed** array of strings `words` and a 2D array of integers `queries`.

Each query `queries[i] = [li, ri]` asks us to find the number of strings present at the indices ranging from `li` to `ri` (both **inclusive**) of `words` that start and end with a vowel.

Return *an array* `ans` *of size* `queries.length`*, where* `ans[i]` *is the answer to the* `i`<sup>th</sup> *query*.

**Note** that the vowel letters are `'a'`, `'e'`, `'i'`, `'o'`, and `'u'`.

**Example 1:**

```
Input: words = ["aba","bcb","ece","aa","e"], queries = [[0,2],[1,4],[1,1]]
Output: [2,3,0]
Explanation: The strings starting and ending with a vowel are "aba", "ece", "aa" and "e".
The answer to the query [0,2] is 2 (strings "aba" and "ece").
to query [1,4] is 3 (strings "ece", "aa", "e").
to query [1,1] is 0.
We return [2,3,0].
```

**Example 2:**

```
Input: words = ["a","e","i"], queries = [[0,2],[0,1],[2,2]]
Output: [3,2,1]
Explanation: Every string satisfies the conditions, so we return [3,2,1].
```

**Constraints:**

- `1 <= words.length <= 105`
- `1 <= words[i].length <= 40`
- `words[i]` consists only of lowercase English letters.
- `sum(words[i].length) <= 3 * 105`
- `1 <= queries.length <= 105`
- `0 <= li <= ri < words.length`

## Hints

- Precompute the prefix sum of strings that start and end with vowels.
- Use unordered\_set to store vowels.
- Check if the first and last characters of the string are present in the vowels set.
- Subtract prefix sum for range \[l-1, r\] to find the number of strings starting and ending with vowels.

## Similar Questions

- [跳跃游戏 VII](https://leetcode.cn/problems/jump-game-vii/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def vowelStrings(self, words: List[str], queries: List[List[int]]) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> vowelStrings(vector<string>& words, vector<vector<int>>& queries) {
        
    }
};
```
