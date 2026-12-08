---
id: "1869"
slug: "longer-contiguous-segments-of-ones-than-zeros"
difficulty: "Easy"
category: "Algorithms"
tags: ["string"]
ac_rate: 68.50892473361536
likes: 46
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/longer-contiguous-segments-of-ones-than-zeros/"
leetcode_com_url: "https://leetcode.com/problems/longer-contiguous-segments-of-ones-than-zeros/"
---

# 1869. 哪种连续子字符串更长 / Longer Contiguous Segments of Ones than Zeros

## 中文题目

给你一个二进制字符串 `s` 。如果字符串中由 `1` 组成的 **最长** 连续子字符串 **严格长于** 由 `0` 组成的 **最长** 连续子字符串，返回 `true` ；否则，返回 `false` 。

- 例如，`s = "110100010"` 中，由 `1` 组成的最长连续子字符串的长度是 `2` ，由 `0` 组成的最长连续子字符串的长度是 `3` 。

注意，如果字符串中不存在 `0` ，此时认为由 `0` 组成的最长连续子字符串的长度是 `0` 。字符串中不存在 `1` 的情况也适用此规则。

**示例 1：**

```
输入：s = "1101"
输出：true
解释：
由 1 组成的最长连续子字符串的长度是 2："1101"
由 0 组成的最长连续子字符串的长度是 1："1101"
由 1 组成的子字符串更长，故返回 true 。
```

**示例 2：**

```
输入：s = "111000"
输出：false
解释：
由 1 组成的最长连续子字符串的长度是 3："111000"
由 0 组成的最长连续子字符串的长度是 3："111000"
由 1 组成的子字符串不比由 0 组成的子字符串长，故返回 false 。
```

**示例 3：**

```
输入：s = "110100010"
输出：false
解释：
由 1 组成的最长连续子字符串的长度是 2："110100010"
由 0 组成的最长连续子字符串的长度是 3："110100010"
由 1 组成的子字符串不比由 0 组成的子字符串长，故返回 false 。
```

**提示：**

- `1 <= s.length <= 100`
- `s[i]` 不是 `'0'` 就是 `'1'`

## English Statement

Given a binary string `s`, return `true` *if the **longest** contiguous segment of* `1`'*s is **strictly longer** than the **longest** contiguous segment of* `0`'*s in* `s`, or return `false` *otherwise*.

- For example, in `s = "110100010"` the longest continuous segment of `1`s has length `2`, and the longest continuous segment of `0`s has length `3`.

Note that if there are no `0`'s, then the longest continuous segment of `0`'s is considered to have a length `0`. The same applies if there is no `1`'s.

**Example 1:**

```
Input: s = "1101"
Output: true
Explanation:
The longest contiguous segment of 1s has length 2: "1101"
The longest contiguous segment of 0s has length 1: "1101"
The segment of 1s is longer, so return true.
```

**Example 2:**

```
Input: s = "111000"
Output: false
Explanation:
The longest contiguous segment of 1s has length 3: "111000"
The longest contiguous segment of 0s has length 3: "111000"
The segment of 1s is not longer, so return false.
```

**Example 3:**

```
Input: s = "110100010"
Output: false
Explanation:
The longest contiguous segment of 1s has length 2: "110100010"
The longest contiguous segment of 0s has length 3: "110100010"
The segment of 1s is not longer, so return false.
```

**Constraints:**

- `1 <= s.length <= 100`
- `s[i]` is either `'0'` or `'1'`.

## Hints

- Check every possible segment of 0s and 1s.
- Is there a way to iterate through the string to keep track of the current character and its count?

## Similar Questions

- [最大连续 1 的个数](https://leetcode.cn/problems/max-consecutive-ones/) (Easy)
- [1 比 0 多的子数组个数](https://leetcode.cn/problems/count-subarrays-with-more-ones-than-zeros/) (Medium)
- [检查二进制字符串字段](https://leetcode.cn/problems/check-if-binary-string-has-at-most-one-segment-of-ones/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def checkZeroOnes(self, s: str) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool checkZeroOnes(string s) {
        
    }
};
```
