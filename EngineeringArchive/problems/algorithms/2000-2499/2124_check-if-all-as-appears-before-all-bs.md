---
id: "2124"
slug: "check-if-all-as-appears-before-all-bs"
difficulty: "Easy"
category: "Algorithms"
tags: ["string"]
ac_rate: 72.4342686699072
likes: 30
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/check-if-all-as-appears-before-all-bs/"
leetcode_com_url: "https://leetcode.com/problems/check-if-all-as-appears-before-all-bs/"
---

# 2124. 检查是否所有 A 都在 B 之前 / Check if All A's Appears Before All B's

## 中文题目

给你一个 **仅** 由字符 `'a'` 和 `'b'` 组成的字符串 `s` 。如果字符串中 **每个**  `'a'` 都出现在 **每个** `'b'` 之前，返回 `true` ；否则，返回 `false` 。

**示例 1：**

```
输入：s = "aaabbb"
输出：true
解释：
'a' 位于下标 0、1 和 2 ；而 'b' 位于下标 3、4 和 5 。
因此，每个 'a' 都出现在每个 'b' 之前，所以返回 true 。
```

**示例 2：**

```
输入：s = "abab"
输出：false
解释：
存在一个 'a' 位于下标 2 ，而一个 'b' 位于下标 1 。
因此，不能满足每个 'a' 都出现在每个 'b' 之前，所以返回 false 。
```

**示例 3：**

```
输入：s = "bbb"
输出：true
解释：
不存在 'a' ，因此可以视作每个 'a' 都出现在每个 'b' 之前，所以返回 true 。
```

**提示：**

- `1 <= s.length <= 100`
- `s[i]` 为 `'a'` 或 `'b'`

## English Statement

Given a string `s` consisting of **only** the characters `'a'` and `'b'`, return `true` *if **every*** `'a'` *appears before **every*** `'b'` *in the string*. Otherwise, return `false`.

**Example 1:**

```
Input: s = "aaabbb"
Output: true
Explanation:
The 'a's are at indices 0, 1, and 2, while the 'b's are at indices 3, 4, and 5.
Hence, every 'a' appears before every 'b' and we return true.
```

**Example 2:**

```
Input: s = "abab"
Output: false
Explanation:
There is an 'a' at index 2 and a 'b' at index 1.
Hence, not every 'a' appears before every 'b' and we return false.
```

**Example 3:**

```
Input: s = "bbb"
Output: true
Explanation:
There are no 'a's, hence, every 'a' appears before every 'b' and we return true.
```

**Constraints:**

- `1 <= s.length <= 100`
- `s[i]` is either `'a'` or `'b'`.

## Hints

- You can check the opposite: check if there is a ‘b’ before an ‘a’. Then, negate and return that answer.
- s should not have any occurrences of “ba” as a substring.

## Similar Questions

- [使字符串平衡的最少删除次数](https://leetcode.cn/problems/minimum-deletions-to-make-string-balanced/) (Medium)
- [检查数组是否经排序和轮转得到](https://leetcode.cn/problems/check-if-array-is-sorted-and-rotated/) (Easy)
- [检查句子中的数字是否递增](https://leetcode.cn/problems/check-if-numbers-are-ascending-in-a-sentence/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def checkString(self, s: str) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool checkString(string s) {
        
    }
};
```
