---
id: "2085"
slug: "count-common-words-with-one-occurrence"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","hash-table","string","counting"]
ac_rate: 77.0738506435525
likes: 37
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/count-common-words-with-one-occurrence/"
leetcode_com_url: "https://leetcode.com/problems/count-common-words-with-one-occurrence/"
---

# 2085. 统计出现过一次的公共字符串 / Count Common Words With One Occurrence

## 中文题目

给你两个字符串数组 `words1` 和 `words2` ，请你返回在两个字符串数组中 **都恰好出现一次** 的字符串的数目。

**示例 1：**

```
输入：words1 = ["leetcode","is","amazing","as","is"], words2 = ["amazing","leetcode","is"]
输出：2
解释：
- "leetcode" 在两个数组中都恰好出现一次，计入答案。
- "amazing" 在两个数组中都恰好出现一次，计入答案。
- "is" 在两个数组中都出现过，但在 words1 中出现了 2 次，不计入答案。
- "as" 在 words1 中出现了一次，但是在 words2 中没有出现过，不计入答案。
所以，有 2 个字符串在两个数组中都恰好出现了一次。
```

**示例 2：**

```
输入：words1 = ["b","bb","bbb"], words2 = ["a","aa","aaa"]
输出：0
解释：没有字符串在两个数组中都恰好出现一次。
```

**示例 3：**

```
输入：words1 = ["a","ab"], words2 = ["a","a","a","ab"]
输出：1
解释：唯一在两个数组中都出现一次的字符串是 "ab" 。
```

**提示：**

- `1 <= words1.length, words2.length <= 1000`
- `1 <= words1[i].length, words2[j].length <= 30`
- `words1[i]` 和 `words2[j]` 都只包含小写英文字母。

## English Statement

Given two string arrays `words1` and `words2`, return *the number of strings that appear **exactly once** in **each** of the two arrays.*

**Example 1:**

```
Input: words1 = ["leetcode","is","amazing","as","is"], words2 = ["amazing","leetcode","is"]
Output: 2
Explanation:
- "leetcode" appears exactly once in each of the two arrays. We count this string.
- "amazing" appears exactly once in each of the two arrays. We count this string.
- "is" appears in each of the two arrays, but there are 2 occurrences of it in words1. We do not count this string.
- "as" appears once in words1, but does not appear in words2. We do not count this string.
Thus, there are 2 strings that appear exactly once in each of the two arrays.
```

**Example 2:**

```
Input: words1 = ["b","bb","bbb"], words2 = ["a","aa","aaa"]
Output: 0
Explanation: There are no strings that appear in each of the two arrays.
```

**Example 3:**

```
Input: words1 = ["a","ab"], words2 = ["a","a","a","ab"]
Output: 1
Explanation: The only string that appears exactly once in each of the two arrays is "ab".
```

**Constraints:**

- `1 <= words1.length, words2.length <= 1000`
- `1 <= words1[i].length, words2[j].length <= 30`
- `words1[i]` and `words2[j]` consists only of lowercase English letters.

## Hints

- Could you try every word?
- Could you use a hash map to achieve a good complexity?

## Similar Questions

- [两个数组的交集](https://leetcode.cn/problems/intersection-of-two-arrays/) (Easy)
- [两句话中的不常见单词](https://leetcode.cn/problems/uncommon-words-from-two-sentences/) (Easy)
- [数组中第 K 个独一无二的字符串](https://leetcode.cn/problems/kth-distinct-string-in-an-array/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def countWords(self, words1: List[str], words2: List[str]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int countWords(vector<string>& words1, vector<string>& words2) {
        
    }
};
```
