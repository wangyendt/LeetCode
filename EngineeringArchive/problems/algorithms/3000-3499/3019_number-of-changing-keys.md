---
id: "3019"
slug: "number-of-changing-keys"
difficulty: "Easy"
category: "Algorithms"
tags: ["string"]
ac_rate: 84.88231011890318
likes: 23
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/number-of-changing-keys/"
leetcode_com_url: "https://leetcode.com/problems/number-of-changing-keys/"
---

# 3019. 按键变更的次数 / Number of Changing Keys

## 中文题目

给你一个下标从 **0** 开始的字符串 `s` ，该字符串由用户输入。按键变更的定义是：使用与上次使用的按键不同的键。例如 `s = "ab"` 表示按键变更一次，而 `s = "bBBb"` 不存在按键变更。

返回用户输入过程中按键变更的次数。

**注意：**`shift` 或 `caps lock` 等修饰键不计入按键变更，也就是说，如果用户先输入字母 `'a'` 然后输入字母 `'A'` ，不算作按键变更。

**示例 1：**

```
输入：s = "aAbBcC"
输出：2
解释： 
从 s[0] = 'a' 到 s[1] = 'A'，不存在按键变更，因为不计入 caps lock 或 shift 。
从 s[1] = 'A' 到 s[2] = 'b'，按键变更。
从 s[2] = 'b' 到 s[3] = 'B'，不存在按键变更，因为不计入 caps lock 或 shift 。
从 s[3] = 'B' 到 s[4] = 'c'，按键变更。
从 s[4] = 'c' 到 s[5] = 'C'，不存在按键变更，因为不计入 caps lock 或 shift 。
```

**示例 2：**

```
输入：s = "AaAaAaaA"
输出：0
解释： 不存在按键变更，因为这个过程中只按下字母 'a' 和 'A' ，不需要进行按键变更。
```

**提示：**

- `1 <= s.length <= 100`
- `s` 仅由英文大写字母和小写字母组成。

## English Statement

You are given a **0-indexed** string `s` typed by a user. Changing a key is defined as using a key different from the last used key. For example, `s = "ab"` has a change of a key while `s = "bBBb"` does not have any.

Return *the number of times the user had to change the key.*

**Note:** Modifiers like `shift` or `caps lock` won't be counted in changing the key that is if a user typed the letter `'a'` and then the letter `'A'` then it will not be considered as a changing of key.

**Example 1:**

```
Input: s = "aAbBcC"
Output: 2
Explanation: 
From s[0] = 'a' to s[1] = 'A', there is no change of key as caps lock or shift is not counted.
From s[1] = 'A' to s[2] = 'b', there is a change of key.
From s[2] = 'b' to s[3] = 'B', there is no change of key as caps lock or shift is not counted.
From s[3] = 'B' to s[4] = 'c', there is a change of key.
From s[4] = 'c' to s[5] = 'C', there is no change of key as caps lock or shift is not counted.

```

**Example 2:**

```
Input: s = "AaAaAaaA"
Output: 0
Explanation: There is no change of key since only the letters 'a' and 'A' are pressed which does not require change of key.
```

**Constraints:**

- `1 <= s.length <= 100`
- `s` consists of only upper case and lower case English letters.

## Hints

- Change all the characters to lowercase and then return the number of indices where the character does not match with the last index character.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def countKeyChanges(self, s: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int countKeyChanges(string s) {
        
    }
};
```
