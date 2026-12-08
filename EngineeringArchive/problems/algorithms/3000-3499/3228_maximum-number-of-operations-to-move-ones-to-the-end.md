---
id: "3228"
slug: "maximum-number-of-operations-to-move-ones-to-the-end"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","string","counting"]
ac_rate: 62.0618233171191
likes: 31
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximum-number-of-operations-to-move-ones-to-the-end/"
leetcode_com_url: "https://leetcode.com/problems/maximum-number-of-operations-to-move-ones-to-the-end/"
---

# 3228. 将 1 移动到末尾的最大操作次数 / Maximum Number of Operations to Move Ones to the End

## 中文题目

给你一个 二进制字符串 `s`。

你可以对这个字符串执行 **任意次** 下述操作：

- 选择字符串中的任一下标 `i`（ `i + 1 < s.length` ），该下标满足 `s[i] == '1'` 且 `s[i + 1] == '0'`。
- 将字符 `s[i]` 向 **右移** 直到它到达字符串的末端或另一个 `'1'`。例如，对于 `s = "010010"`，如果我们选择 `i = 1`，结果字符串将会是 `s = "000110"`。

返回你能执行的 **最大** 操作次数。

**示例 1：**

**输入：** s = "1001101"

**输出：** 4

**解释：**

可以执行以下操作：

- 选择下标 `i = 0`。结果字符串为 `s = "0011101"`。
- 选择下标 `i = 4`。结果字符串为 `s = "0011011"`。
- 选择下标 `i = 3`。结果字符串为 `s = "0010111"`。
- 选择下标 `i = 2`。结果字符串为 `s = "0001111"`。

**示例 2：**

**输入：** s = "00111"

**输出：** 0

**提示：**

- `1 <= s.length <= 105`
- `s[i]` 为 `'0'` 或 `'1'`。

## English Statement

You are given a binary string `s`.

You can perform the following operation on the string **any** number of times:

- Choose **any** index `i` from the string where `i + 1 < s.length` such that `s[i] == '1'` and `s[i + 1] == '0'`.
- Move the character `s[i]` to the **right** until it reaches the end of the string or another `'1'`. For example, for `s = "010010"`, if we choose `i = 1`, the resulting string will be `s = "000110"`.

Return the **maximum** number of operations that you can perform.

**Example 1:**

**Input:** s = "1001101"

**Output:** 4

**Explanation:**

We can perform the following operations:

- Choose index `i = 0`. The resulting string is `s = "0011101"`.
- Choose index `i = 4`. The resulting string is `s = "0011011"`.
- Choose index `i = 3`. The resulting string is `s = "0010111"`.
- Choose index `i = 2`. The resulting string is `s = "0001111"`.

**Example 2:**

**Input:** s = "00111"

**Output:** 0

**Constraints:**

- `1 <= s.length <= 105`
- `s[i]` is either `'0'` or `'1'`.

## Hints

- It is optimal to perform the operation on the lowest index possible each time.
- Traverse the string from left to right and perform the operation every time it is possible.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maxOperations(self, s: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maxOperations(string s) {
        
    }
};
```
