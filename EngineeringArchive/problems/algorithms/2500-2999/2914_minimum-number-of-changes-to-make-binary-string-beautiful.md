---
id: "2914"
slug: "minimum-number-of-changes-to-make-binary-string-beautiful"
difficulty: "Medium"
category: "Algorithms"
tags: ["string"]
ac_rate: 82.27812521959103
likes: 21
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-number-of-changes-to-make-binary-string-beautiful/"
leetcode_com_url: "https://leetcode.com/problems/minimum-number-of-changes-to-make-binary-string-beautiful/"
---

# 2914. 使二进制字符串变美丽的最少修改次数 / Minimum Number of Changes to Make Binary String Beautiful

## 中文题目

给你一个长度为偶数下标从 **0** 开始的二进制字符串 `s` 。

如果可以将一个字符串分割成一个或者更多满足以下条件的子字符串，那么我们称这个字符串是 **美丽的** ：

- 每个子字符串的长度都是 **偶数** 。
- 每个子字符串都 **只** 包含 `1` 或 **只** 包含 `0` 。

你可以将 `s` 中任一字符改成 `0` 或者 `1` 。

请你返回让字符串 `s` 美丽的 **最少** 字符修改次数。

**示例 1：**

```
输入：s = "1001"
输出：2
解释：我们将 s[1] 改为 1 ，且将 s[3] 改为 0 ，得到字符串 "1100" 。
字符串 "1100" 是美丽的，因为我们可以将它分割成 "11|00" 。
将字符串变美丽最少需要 2 次修改。
```

**示例 2：**

```
输入：s = "10"
输出：1
解释：我们将 s[1] 改为 1 ，得到字符串 "11" 。
字符串 "11" 是美丽的，因为它已经是美丽的。
将字符串变美丽最少需要 1 次修改。
```

**示例 3：**

```
输入：s = "0000"
输出：0
解释：不需要进行任何修改，字符串 "0000" 已经是美丽字符串。
```

**提示：**

- `2 <= s.length <= 105`
- `s` 的长度为偶数。
- `s[i]` 要么是 `'0'` ，要么是 `'1'` 。

## English Statement

You are given a **0-indexed** binary string `s` having an even length.

A string is **beautiful** if it's possible to partition it into one or more substrings such that:

- Each substring has an **even length**.
- Each substring contains **only** `1`'s or **only** `0`'s.

You can change any character in `s` to `0` or `1`.

Return *the **minimum** number of changes required to make the string* `s` *beautiful*.

**Example 1:**

```
Input: s = "1001"
Output: 2
Explanation: We change s[1] to 1 and s[3] to 0 to get string "1100".
It can be seen that the string "1100" is beautiful because we can partition it into "11|00".
It can be proven that 2 is the minimum number of changes needed to make the string beautiful.
```

**Example 2:**

```
Input: s = "10"
Output: 1
Explanation: We change s[1] to 1 to get string "11".
It can be seen that the string "11" is beautiful because we can partition it into "11".
It can be proven that 1 is the minimum number of changes needed to make the string beautiful.
```

**Example 3:**

```
Input: s = "0000"
Output: 0
Explanation: We don't need to make any changes as the string "0000" is beautiful already.
```

**Constraints:**

- `2 <= s.length <= 105`
- `s` has an even length.
- `s[i]` is either `'0'` or `'1'`.

## Hints

- For any valid partition, since each part consists of an even number of the same characters, we can further partition each part into lengths of exactly `2`.
- After noticing the first hint, we can decompose the whole string into disjoint blocks of size `2` and find the minimum number of changes required to make those blocks beautiful.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minChanges(self, s: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minChanges(string s) {
        
    }
};
```
