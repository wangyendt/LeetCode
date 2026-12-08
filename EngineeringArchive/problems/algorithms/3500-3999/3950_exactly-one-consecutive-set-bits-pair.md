---
id: "3950"
slug: "exactly-one-consecutive-set-bits-pair"
difficulty: "Easy"
category: "Algorithms"
tags: ["bit-manipulation"]
ac_rate: 52.371759514616656
likes: 0
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/exactly-one-consecutive-set-bits-pair/"
leetcode_com_url: "https://leetcode.com/problems/exactly-one-consecutive-set-bits-pair/"
---

# 3950. 恰好一对连续置位 / Exactly One Consecutive Set Bits Pair

## 中文题目

给你一个整数 `n` 。

如果其二进制表示中 **恰好** 仅包含 **一对** **相邻的置位** ，则返回 `true` ，否则返回 `false` 。

整数中的 **置位** 是指其 **二进制** 表示中的 `1` 。

**示例 1：**

**输入：** n = 6

**输出：** true

**解释：**

- 6 的二进制表示为 `110` 。
- 恰好存在一对相邻的置位（`"11"`）。因此，答案为 `true` 。

**示例 2：**

**输入：** n = 5

**输出：** false

**解释：**

- 5 的二进制表示为 `101` 。
- 不存在相邻的置位。因此，答案为 `false` 。

**提示：**

- `0 <= n <= 105`

## English Statement

You are given an integer `n`.

Return `true` if its binary representation contains **exactly one adjacent pair** of set bits, and `false` otherwise.

**Example 1:**

**Input:** n = 6

**Output:** true

**Explanation:**

- Binary representation of 6 is `110`.
- There is exactly one adjacent pair of set bits (`"11"`). Thus, the answer is `true`​​​​​​​.

**Example 2:**

**Input:** n = 5

**Output:** false

**Explanation:**

- Binary representation of 5 is `101`.
- There is no adjacent pair of set bits. Thus, the answer is `false`​​​​​​​.

**Constraints:**

- `0 <= n <= 105`

## Hints

- Pure simulation problem.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def consecutiveSetBits(self, n: int) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool consecutiveSetBits(int n) {
        
    }
};
```
