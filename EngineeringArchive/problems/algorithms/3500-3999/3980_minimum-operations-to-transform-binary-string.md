---
id: "3980"
slug: "minimum-operations-to-transform-binary-string"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","string","dynamic-programming"]
ac_rate: 48.01324503311258
likes: 5
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-operations-to-transform-binary-string/"
leetcode_com_url: "https://leetcode.com/problems/minimum-operations-to-transform-binary-string/"
---

# 3980. 变换二进制字符串的最少操作次数 / Minimum Operations to Transform Binary String

## 中文题目

给你两个长度同为 `n` 的二进制字符串 `s1` 和 `s2` 。

你可以对 `s1` 以任意顺序执行以下操作 **任意** 次：

- 选择一个满足 `s1[i]` 为 `'0'` 的下标 `i` ，并将其更改为 `'1'` 。
- 选择一个满足 `0 <= i < n - 1` 且 `s1[i]` 和 `s1[i + 1]` 均为 `'1'` 的下标 `i` 。将这两个字符都更改为 `'0'` 。

返回使 `s1` **等于** `s2` 所需的 **最小** 操作次数。如果无法使 `s1` 等于 `s2` ，则返回 -1 。

**示例 1：**

**输入：** s1 = "11", s2 = "00"

**输出：** 1

**解释：**

在一次操作中将下标 0 和 1 从 `'1'` 更改为 `'0'` ，这样 `"11"` 就变成了 `"00"` 。因此，答案为 1 。

**示例 2：**

**输入：** s1 = "01", s2 = "10"

**输出：** 3

**解释：**

- 将下标 0 从 `'0'` 更改为 `'1'` ，这样 `"01"` 就变成了 `"11"` 。
- 将下标 0 和 1 从 `'1'` 更改为 `'0'` ，这样 `"11"` 就变成了 `"00"` 。
- 将下标 0 从 `'0'` 更改为 `'1'` ，这样 `"00"` 就变成了 `"10"` 。
- 因此，答案为 3 。

**示例 3：**

**输入：** s1 = "1", s2 = "0"

**输出：** -1

**解释：**

第一个操作不能将 `'1'` 更改为 `'0'` ，而第二个操作需要两个相邻的字符。因此，这是不可能的。

**提示：**

- `1 <= n == s1.length == s2.length <= 105`
- `s1` 和 `s2` 仅由 `'0'` 和 `'1'` 组成。

## English Statement

You are given two binary strings `s1` and `s2` of the same length `n`.

You can perform the following operations on `s1` any number of times, in any order:

- Choose an index `i` such that `s1[i] == '0'`, and change it to `'1'`.
- Choose an index `i` such that `0 <= i < n - 1`, and both `s1[i]` and `s1[i + 1]` are `'1'`. Change both characters to `'0'`.

Return the **minimum** number of operations required to make `s1` equal to `s2`. If it is impossible, return -1.

**Example 1:**

**Input:** s1 = "11", s2 = "00"

**Output:** 1

**Explanation:**

Change indices 0 and 1 from `'1'` to `'0'` in one operation, so `"11"` becomes `"00"`. Thus, the answer is 1.

**Example 2:**

**Input:** s1 = "01", s2 = "10"

**Output:** 3

**Explanation:**

- Change index 0 from `'0'` to `'1'`, so `"01"` becomes `"11"`.
- Change indices 0 and 1 from `'1'` to `'0'`, so `"11"` becomes `"00"`.
- Change index 0 from `'0'` to `'1'`, so `"00"` becomes `"10"`.
- Thus, the answer is 3.

**Example 3:**

**Input:** s1 = "1", s2 = "0"

**Output:** -1

**Explanation:**

The first operation cannot change `'1'` to `'0'`, and the second operation requires two adjacent characters. Therefore, it is impossible.

**Constraints:**

- `1 <= n == s1.length == s2.length <= 105`
- `s1` and `s2` consist only of `'0'` and `'1'`.

## Hints

- The first operation is the only way to change a `'0'` into a `'1'`.
- The second operation is the only way to change a `'1'` into a `'0'`, but it affects two adjacent positions at once.
- Use dynamic programming from left to right. When processing position `i`, keep enough information to know whether position `i` has already been affected by an operation involving position `i - 1`.
- For each position, either make it match directly, or use the second operation on the pair `(i, i + 1)` after making both characters `'1'` if necessary.
- Handle the case `n == 1` separately, since the second operation cannot be used.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minOperations(self, s1: str, s2: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minOperations(string s1, string s2) {
        
    }
};
```
