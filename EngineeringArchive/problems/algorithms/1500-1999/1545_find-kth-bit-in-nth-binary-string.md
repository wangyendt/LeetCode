---
id: "1545"
slug: "find-kth-bit-in-nth-binary-string"
difficulty: "Medium"
category: "Algorithms"
tags: ["recursion","string","simulation"]
ac_rate: 63.78472733390818
likes: 104
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/find-kth-bit-in-nth-binary-string/"
leetcode_com_url: "https://leetcode.com/problems/find-kth-bit-in-nth-binary-string/"
---

# 1545. 找出第 N 个二进制字符串中的第 K 位 / Find Kth Bit in Nth Binary String

## 中文题目

给你两个正整数 `n` 和 `k`，二进制字符串 `Sn` 的形成规则如下：

- `S1 = "0"`
- 当 `i > 1` 时，`Si = Si-1 + "1" + reverse(invert(Si-1))`

其中 `+` 表示串联操作，`reverse(x)` 返回反转 `x` 后得到的字符串，而 `invert(x)` 则会翻转 x 中的每一位（0 变为 1，而 1 变为 0）。

例如，符合上述描述的序列的前 4 个字符串依次是：

- `S1 = "0"`
- `S2 = "011"`
- `S3 = "0111001"`
- `S4 = "011100110110001"`

请你返回 `Sn` 的 **第 `k` 位字符** ，题目数据保证 `k` 一定在 `Sn` 长度范围以内。

**示例 1：**

```
输入：n = 3, k = 1
输出："0"
解释：S3 为 "0111001"，其第 1 位为 "0" 。
```

**示例 2：**

```
输入：n = 4, k = 11
输出："1"
解释：S4 为 "011100110110001"，其第 11 位为 "1" 。
```

**示例 3：**

```
输入：n = 1, k = 1
输出："0"
```

**示例 4：**

```
输入：n = 2, k = 3
输出："1"
```

**提示：**

- `1 <= n <= 20`
- `1 <= k <= 2n - 1`

## English Statement

Given two positive integers `n` and `k`, the binary string `Sn` is formed as follows:

- `S1 = "0"`
- `Si = Si - 1 + "1" + reverse(invert(Si - 1))` for `i > 1`

Where `+` denotes the concatenation operation, `reverse(x)` returns the reversed string `x`, and `invert(x)` inverts all the bits in `x` (`0` changes to `1` and `1` changes to `0`).

For example, the first four strings in the above sequence are:

- `S1 = "0"`
- `S2 = "011"`
- `S3 = "0111001"`
- `S4 = "011100110110001"`

Return *the* `kth` *bit* *in* `Sn`. It is guaranteed that `k` is valid for the given `n`.

**Example 1:**

```
Input: n = 3, k = 1
Output: "0"
Explanation: S3 is "0111001".
The 1st bit is "0".
```

**Example 2:**

```
Input: n = 4, k = 11
Output: "1"
Explanation: S4 is "011100110110001".
The 11th bit is "1".
```

**Constraints:**

- `1 <= n <= 20`
- `1 <= k <= 2n - 1`

## Hints

- Since n is small, we can simply simulate the process of constructing S1 to Sn.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def findKthBit(self, n: int, k: int) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    char findKthBit(int n, int k) {
        
    }
};
```
