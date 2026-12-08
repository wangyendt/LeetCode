---
id: "3821"
slug: "find-nth-smallest-integer-with-k-one-bits"
difficulty: "Hard"
category: "Algorithms"
tags: ["bit-manipulation","math","combinatorics"]
ac_rate: 55.41044776119403
likes: 6
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-nth-smallest-integer-with-k-one-bits/"
leetcode_com_url: "https://leetcode.com/problems/find-nth-smallest-integer-with-k-one-bits/"
---

# 3821. 二进制中恰好K个1的第N小整数 / Find Nth Smallest Integer With K One Bits

## 中文题目

给你两个正整数 `n` 和 `k`。

返回一个整数，表示其二进制表示中 **恰好** 包含 `k` 个 1 的第 `n` 小的正整数。题目保证答案 **严格小于** `250`。

**示例 1：**

**输入：** n = 4, k = 2

**输出：** 9

**解释：**

二进制表示中恰好包含 `k = 2` 个 1 的前 4 个正整数分别是：

- `3 = 112`
- `5 = 1012`
- `6 = 1102`
- `9 = 10012`

**示例 2：**

**输入：** n = 3, k = 1

**输出：** 4

**解释：**

二进制表示中恰好包含 `k = 1` 个 1 的前 3 个正整数分别是：

- `1 = 12`
- `2 = 102`
- `4 = 1002`

**提示：**

- `1 <= n <= 250`
- `1 <= k <= 50`
- 答案严格小于 `250`。

## English Statement

You are given two positive integers `n` and `k`.

Return an integer denoting the `nth` smallest positive integer that has **exactly** `k` ones in its binary representation. It is guaranteed that the answer is **strictly less** than `250`.

**Example 1:**

**Input:** n = 4, k = 2

**Output:** 9

**Explanation:**

The 4 smallest positive integers that have exactly `k = 2` ones in their binary representations are:

- `3 = 112`
- `5 = 1012`
- `6 = 1102`
- `9 = 10012`

**Example 2:**

**Input:** n = 3, k = 1

**Output:** 4

**Explanation:**

The 3 smallest positive integers that have exactly `k = 1` one in their binary representations are:

- `1 = 12`
- `2 = 102`
- `4 = 1002`

**Constraints:**

- `1 <= n <= 250`
- `1 <= k <= 50`
- The answer is strictly less than `250`.

## Hints

- Since the answer is strictly less than `250`, we can iterate over the number of bits (the length) of the result.
- Precompute binomial coefficients `C(n, k)` to count how many numbers with exactly `k` set bits exist for a given length.
- Determine the position of the most significant bit first, then greedily determine the remaining bits from MSB to LSB based on the remaining count `n`.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def nthSmallest(self, n: int, k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long nthSmallest(long long n, int k) {
        
    }
};
```
