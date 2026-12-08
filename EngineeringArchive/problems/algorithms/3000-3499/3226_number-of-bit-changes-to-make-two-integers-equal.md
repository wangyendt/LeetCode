---
id: "3226"
slug: "number-of-bit-changes-to-make-two-integers-equal"
difficulty: "Easy"
category: "Algorithms"
tags: ["bit-manipulation"]
ac_rate: 75.64451599157216
likes: 43
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/number-of-bit-changes-to-make-two-integers-equal/"
leetcode_com_url: "https://leetcode.com/problems/number-of-bit-changes-to-make-two-integers-equal/"
---

# 3226. 使两个整数相等的位更改次数 / Number of Bit Changes to Make Two Integers Equal

## 中文题目

给你两个正整数 `n` 和 `k`。

你可以选择 `n` 的 **二进制表示** 中任意一个值为 1 的位，并将其改为 0。

返回使得 `n` 等于 `k` 所需要的更改次数。如果无法实现，返回 -1。

**示例 1：**

**输入：** n = 13, k = 4

**输出：** 2

**解释：**  
 最初，`n` 和 `k` 的二进制表示分别为 `n = (1101)2` 和 `k = (0100)2`，

我们可以改变 `n` 的第一位和第四位。结果整数为 `n = (0100)2 = k`。

**示例 2：**

**输入：** n = 21, k = 21

**输出：** 0

**解释：**  
 `n` 和 `k` 已经相等，因此不需要更改。

**示例 3：**

**输入：** n = 14, k = 13

**输出：** -1

**解释：**  
 无法使 `n` 等于 `k`。

**提示：**

- `1 <= n, k <= 106`

## English Statement

You are given two positive integers `n` and `k`.

You can choose **any** bit in the **binary representation** of `n` that is equal to 1 and change it to 0.

Return the *number of changes* needed to make `n` equal to `k`. If it is impossible, return -1.

**Example 1:**

**Input:** n = 13, k = 4

**Output:** 2

**Explanation:**  
 Initially, the binary representations of `n` and `k` are `n = (1101)2` and `k = (0100)2`.  
 We can change the first and fourth bits of `n`. The resulting integer is `n = (0100)2 = k`.

**Example 2:**

**Input:** n = 21, k = 21

**Output:** 0

**Explanation:**  
 `n` and `k` are already equal, so no changes are needed.

**Example 3:**

**Input:** n = 14, k = 13

**Output:** -1

**Explanation:**  
 It is not possible to make `n` equal to `k`.

**Constraints:**

- `1 <= n, k <= 106`

## Hints

- Find the binary representations of `n` and `k`.
- Any bit that is equal to 1 in `n` and equal to 0 in `k` needs to be changed.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minChanges(self, n: int, k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minChanges(int n, int k) {
        
    }
};
```
