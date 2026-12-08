---
id: "1002"
slug: "find-common-characters"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","hash-table","string"]
ac_rate: 70.31685005965797
likes: 408
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-common-characters/"
leetcode_com_url: "https://leetcode.com/problems/find-common-characters/"
---

# 1002. 查找共用字符 / Find Common Characters

## 中文题目

给你一个字符串数组 `words` ，请你找出所有在 `words` 的每个字符串中都出现的共用字符（**包括重复字符**），并以数组形式返回。你可以按 **任意顺序** 返回答案。

**示例 1：**

```
输入：words = ["bella","label","roller"]
输出：["e","l","l"]
```

**示例 2：**

```
输入：words = ["cool","lock","cook"]
输出：["c","o"]
```

**提示：**

- `1 <= words.length <= 100`
- `1 <= words[i].length <= 100`
- `words[i]` 由小写英文字母组成

## English Statement

Given a string array `words`, return *an array of all characters that show up in all strings within the* `words` *(including duplicates)*. You may return the answer in **any order**.

**Example 1:**

```
Input: words = ["bella","label","roller"]
Output: ["e","l","l"]
```

**Example 2:**

```
Input: words = ["cool","lock","cook"]
Output: ["c","o"]
```

**Constraints:**

- `1 <= words.length <= 100`
- `1 <= words[i].length <= 100`
- `words[i]` consists of lowercase English letters.

## Hints

_No hints available._

## Similar Questions

- [两个数组的交集 II](https://leetcode.cn/problems/intersection-of-two-arrays-ii/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def commonChars(self, words: List[str]) -> List[str]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<string> commonChars(vector<string>& words) {
        
    }
};
```
