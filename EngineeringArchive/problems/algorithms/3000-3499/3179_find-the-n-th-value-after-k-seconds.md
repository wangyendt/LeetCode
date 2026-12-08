---
id: "3179"
slug: "find-the-n-th-value-after-k-seconds"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","math","combinatorics","prefix-sum","simulation"]
ac_rate: 59.872268907563026
likes: 12
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-the-n-th-value-after-k-seconds/"
leetcode_com_url: "https://leetcode.com/problems/find-the-n-th-value-after-k-seconds/"
---

# 3179. K 秒后第 N 个元素的值 / Find the N-th Value After K Seconds

## 中文题目

给你两个整数 `n` 和 `k`。

最初，你有一个长度为 `n` 的整数数组 `a`，对所有 `0 <= i <= n - 1`，都有 `a[i] = 1` 。每过一秒，你会同时更新每个元素为其前面所有元素的和加上该元素本身。例如，一秒后，`a[0]` 保持不变，`a[1]` 变为 `a[0] + a[1]`，`a[2]` 变为 `a[0] + a[1] + a[2]`，以此类推。

返回 `k` 秒后 `a[n - 1]` 的**值**。

由于答案可能非常大，返回其对 `109 + 7` **取余** 后的结果。

**示例 1：**

**输入：**n = 4, k = 5

**输出：**56

**解释：**

| 时间（秒） | 数组状态 |
| --- | --- |
| 0 | \[1,1,1,1\] |
| 1 | \[1,2,3,4\] |
| 2 | \[1,3,6,10\] |
| 3 | \[1,4,10,20\] |
| 4 | \[1,5,15,35\] |
| 5 | \[1,6,21,56\] |

**示例 2：**

**输入：**n = 5, k = 3

**输出：**35

**解释：**

| 时间（秒） | 数组状态 |
| --- | --- |
| 0 | \[1,1,1,1,1\] |
| 1 | \[1,2,3,4,5\] |
| 2 | \[1,3,6,10,15\] |
| 3 | \[1,4,10,20,35\] |

**提示：**

- `1 <= n, k <= 1000`

## English Statement

You are given two integers `n` and `k`.

Initially, you start with an array `a` of `n` integers where `a[i] = 1` for all `0 <= i <= n - 1`. After each second, you simultaneously update each element to be the sum of all its preceding elements plus the element itself. For example, after one second, `a[0]` remains the same, `a[1]` becomes `a[0] + a[1]`, `a[2]` becomes `a[0] + a[1] + a[2]`, and so on.

Return the **value** of `a[n - 1]` after `k` seconds.

Since the answer may be very large, return it **modulo** `109 + 7`.

**Example 1:**

**Input:** n = 4, k = 5

**Output:** 56

**Explanation:**

| Second | State After |
| --- | --- |
| 0 | \[1,1,1,1\] |
| 1 | \[1,2,3,4\] |
| 2 | \[1,3,6,10\] |
| 3 | \[1,4,10,20\] |
| 4 | \[1,5,15,35\] |
| 5 | \[1,6,21,56\] |

**Example 2:**

**Input:** n = 5, k = 3

**Output:** 35

**Explanation:**

| Second | State After |
| --- | --- |
| 0 | \[1,1,1,1,1\] |
| 1 | \[1,2,3,4,5\] |
| 2 | \[1,3,6,10,15\] |
| 3 | \[1,4,10,20,35\] |

**Constraints:**

- `1 <= n, k <= 1000`

## Hints

- Calculate the prefix sum array of `nums`, `k` times.

## Similar Questions

- [左右元素和的差值](https://leetcode.cn/problems/left-and-right-sum-differences/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def valueAfterKSeconds(self, n: int, k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int valueAfterKSeconds(int n, int k) {
        
    }
};
```
