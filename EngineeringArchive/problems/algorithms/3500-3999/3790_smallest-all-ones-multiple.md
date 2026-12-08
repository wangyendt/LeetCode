---
id: "3790"
slug: "smallest-all-ones-multiple"
difficulty: "Medium"
category: "Algorithms"
tags: ["hash-table","math"]
ac_rate: 48.318667504714014
likes: 8
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/smallest-all-ones-multiple/"
leetcode_com_url: "https://leetcode.com/problems/smallest-all-ones-multiple/"
---

# 3790. 最小全 1 倍数 / Smallest All-Ones Multiple

## 中文题目

给你一个正整数 `k`。

找出满足以下条件的 **最小** 整数 `n`：`n` 能被 `k` 整除，且其十进制表示中 **只包含数字 1**（例如：1、11、111、……）。

返回一个整数，表示 `n` 的十进制表示的 **位数** 。如果不存在这样的 `n`，则返回 `-1`。

**示例 1：**

**输入：** k = 3

**输出：** 3

**解释：**

`n = 111`，因为 111 能被 3 整除，但 1 和 11 不能。`n = 111` 的长度为 3。

**示例 2：**

**输入：** k = 7

**输出：** 6

**解释：**

`n = 111111`。`n = 111111` 的长度为 6。

**示例 3：**

**输入：** k = 2

**输出：** -1

**解释：**

不存在满足条件且为 2 的倍数的有效 `n`。

**提示：**

- `2 <= k <= 105`

## English Statement

You are given a positive integer `k`.

Find the **smallest** integer `n` divisible by `k` that consists of **only the digit 1** in its decimal representation (e.g., 1, 11, 111, ...).

Return an integer denoting the **number of digits** in the decimal representation of `n`. If no such `n` exists, return `-1`.

**Example 1:**

**Input:** k = 3

**Output:** 3

**Explanation:**

`n = 111` because 111 is divisible by 3, but 1 and 11 are not. The length of `n = 111` is 3.

**Example 2:**

**Input:** k = 7

**Output:** 6

**Explanation:**

`n = 111111`. The length of `n = 111111` is 6.

**Example 3:**

**Input:** k = 2

**Output:** -1

**Explanation:**

There does not exist a valid `n` that is a multiple of 2.

**Constraints:**

- `2 <= k <= 105`

## Hints

- Notice that `n % k` should be `0`.
- Build the number digit-by-digit using only modulo `k`. Start with remainder `rem = 1 % k`. Repeatedly update `rem = (rem * 10 + 1) % k` while counting how many `1`s have been appended.
- Continue until `rem == 0` or a remainder repeats (which indicates a cycle and that no such `n` exists).

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minAllOneMultiple(self, k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minAllOneMultiple(int k) {
        
    }
};
```
