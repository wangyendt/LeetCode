---
id: "2546"
slug: "apply-bitwise-operations-to-make-strings-equal"
difficulty: "Medium"
category: "Algorithms"
tags: ["bit-manipulation","string"]
ac_rate: 47.82213567023694
likes: 35
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/apply-bitwise-operations-to-make-strings-equal/"
leetcode_com_url: "https://leetcode.com/problems/apply-bitwise-operations-to-make-strings-equal/"
---

# 2546. 执行逐位运算使字符串相等 / Apply Bitwise Operations to Make Strings Equal

## 中文题目

给你两个下标从 **0** 开始的 **二元** 字符串 `s` 和 `target` ，两个字符串的长度均为 `n` 。你可以对 `s` 执行下述操作 **任意** 次：

- 选择两个 **不同** 的下标 `i` 和 `j` ，其中 `0 <= i, j < n` 。
- 同时，将 `s[i]` 替换为 (`s[i]` **OR** `s[j]`) ，`s[j]` 替换为 (`s[i]` **XOR** `s[j]`) 。

例如，如果 `s = "0110"` ，你可以选择 `i = 0` 和 `j = 2`，然后同时将 `s[0]` 替换为 (`s[0]` **OR** `s[2]` = `0` **OR** `1` = `1`)，并将 `s[2]` 替换为 (`s[0]` **XOR** `s[2]` = `0` **XOR** `1` = `1`)，最终得到 `s = "1110"` 。

如果可以使 `s` 等于 `target` ，返回 `true` ，否则，返回 `false` 。

**示例 1：**

```
输入：s = "1010", target = "0110"
输出：true
解释：可以执行下述操作：
- 选择 i = 2 和 j = 0 ，得到 s = "0010".
- 选择 i = 2 和 j = 1 ，得到 s = "0110".
可以使 s 等于 target ，返回 true 。
```

**示例 2：**

```
输入：s = "11", target = "00"
输出：false
解释：执行任意次操作都无法使 s 等于 target 。
```

**提示：**

- `n == s.length == target.length`
- `2 <= n <= 105`
- `s` 和 `target` 仅由数字 `0` 和 `1` 组成

## English Statement

You are given two **0-indexed binary** strings `s` and `target` of the same length `n`. You can do the following operation on `s` **any** number of times:

- Choose two **different** indices `i` and `j` where `0 <= i, j < n`.
- Simultaneously, replace `s[i]` with (`s[i]` **OR** `s[j]`) and `s[j]` with (`s[i]` **XOR** `s[j]`).

For example, if `s = "0110"`, you can choose `i = 0` and `j = 2`, then simultaneously replace `s[0]` with (`s[0]` **OR** `s[2]` = `0` **OR** `1` = `1`), and `s[2]` with (`s[0]` **XOR** `s[2]` = `0` **XOR** `1` = `1`), so we will have `s = "1110"`.

Return `true` *if you can make the string* `s` *equal to* `target`*, or* `false` *otherwise*.

**Example 1:**

```
Input: s = "1010", target = "0110"
Output: true
Explanation: We can do the following operations:
- Choose i = 2 and j = 0. We have now s = "0010".
- Choose i = 2 and j = 1. We have now s = "0110".
Since we can make s equal to target, we return true.
```

**Example 2:**

```
Input: s = "11", target = "00"
Output: false
Explanation: It is not possible to make s equal to target with any number of operations.
```

**Constraints:**

- `n == s.length == target.length`
- `2 <= n <= 105`
- `s` and `target` consist of only the digits `0` and `1`.

## Hints

- Think of when it is impossible to convert the string to the target.
- If exactly one of the strings is having all 0’s, then it is impossible. And it is possible in all other cases. Why is that true?

## Similar Questions

- [使整数变为 0 的最少操作次数](https://leetcode.cn/problems/minimum-one-bit-operations-to-make-integers-zero/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def makeStringsEqual(self, s: str, target: str) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool makeStringsEqual(string s, string target) {
        
    }
};
```
