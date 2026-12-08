---
id: "2937"
slug: "make-three-strings-equal"
difficulty: "Easy"
category: "Algorithms"
tags: ["string"]
ac_rate: 49.5609432816038
likes: 11
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/make-three-strings-equal/"
leetcode_com_url: "https://leetcode.com/problems/make-three-strings-equal/"
---

# 2937. 使三个字符串相等 / Make Three Strings Equal

## 中文题目

给你三个字符串 `s1`、`s2` 和 `s3`。 你可以根据需要对这三个字符串执行以下操作 **任意次数** 。

在每次操作中，你可以选择其中一个长度至少为 `2` 的字符串  并删除其 **最右位置上** 的字符。

如果存在某种方法能够使这三个字符串相等，请返回使它们相等所需的 **最小** 操作次数；否则，返回 `-1`。

**示例 1：**

```
输入：s1 = "abc"，s2 = "abb"，s3 = "ab"
输出：2
解释：对 s1 和 s2 进行一次操作后，可以得到三个相等的字符串。
可以证明，不可能用少于两次操作使它们相等。
```

**示例 2：**

```
输入：s1 = "dac"，s2 = "bac"，s3 = "cac"
输出：-1
解释：因为 s1 和 s2 的最左位置上的字母不相等，所以无论进行多少次操作，它们都不可能相等。因此答案是 -1 。
```

**提示：**

- `1 <= s1.length, s2.length, s3.length <= 100`
- `s1`、`s2` 和 `s3` 仅由小写英文字母组成。

## English Statement

You are given three strings: `s1`, `s2`, and `s3`. In one operation you can choose one of these strings and delete its **rightmost** character. Note that you **cannot** completely empty a string.

Return the *minimum number of operations* required to make the strings equal*.* If it is impossible to make them equal, return `-1`.

**Example 1:**

**Input:** s1 = "abc", s2 = "abb", s3 = "ab"

**Output:** 2

**Explanation:** Deleting the rightmost character from both `s1` and `s2` will result in three equal strings.

**Example 2:**

**Input:** s1 = "dac", s2 = "bac", s3 = "cac"

**Output:** -1

**Explanation:** Since the first letters of `s1` and `s2` differ, they cannot be made equal.

**Constraints:**

- `1 <= s1.length, s2.length, s3.length <= 100`
- `s1`, `s2` and `s3` consist only of lowercase English letters.

## Hints

- Calculate the length of the longest common prefix of the `3` strings.

## Similar Questions

- [两个字符串的删除操作](https://leetcode.cn/problems/delete-operation-for-two-strings/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def findMinimumOperations(self, s1: str, s2: str, s3: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int findMinimumOperations(string s1, string s2, string s3) {
        
    }
};
```
