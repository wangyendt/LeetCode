---
id: "3133"
slug: "minimum-array-end"
difficulty: "Medium"
category: "Algorithms"
tags: ["bit-manipulation"]
ac_rate: 54.01598891742908
likes: 71
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-array-end/"
leetcode_com_url: "https://leetcode.com/problems/minimum-array-end/"
---

# 3133. 数组最后一个元素的最小值 / Minimum Array End

## 中文题目

给你两个整数 `n` 和 `x` 。你需要构造一个长度为 `n` 的 **正整数** 数组 `nums` ，对于所有 `0 <= i < n - 1` ，满足 `nums[i + 1]` **大于** `nums[i]` ，并且数组 `nums` 中所有元素的按位 `AND` 运算结果为 `x` 。

返回 `nums[n - 1]` 可能的 **最小** 值。

**示例 1：**

**输入：**n = 3, x = 4

**输出：**6

**解释：**

数组 `nums` 可以是 `[4,5,6]` ，最后一个元素为 `6` 。

**示例 2：**

**输入：**n = 2, x = 7

**输出：**15

**解释：**

数组 `nums` 可以是 `[7,15]` ，最后一个元素为 `15` 。

**提示：**

- `1 <= n, x <= 108`

## English Statement

You are given two integers `n` and `x`. You have to construct an array of **positive** integers `nums` of size `n` where for every `0 <= i < n - 1`, `nums[i + 1]` is **greater than** `nums[i]`, and the result of the bitwise `AND` operation between all elements of `nums` is `x`.

Return the **minimum** possible value of `nums[n - 1]`.

**Example 1:**

**Input:** n = 3, x = 4

**Output:** 6

**Explanation:**

`nums` can be `[4,5,6]` and its last element is 6.

**Example 2:**

**Input:** n = 2, x = 7

**Output:** 15

**Explanation:**

`nums` can be `[7,15]` and its last element is 15.

**Constraints:**

- `1 <= n, x <= 108`

## Hints

- Each element of the array should be obtained by “merging” `x` and `v` where `v = 0, 1, 2, …(n - 1)`.
- To merge `x` with another number `v`, keep the set bits of `x` untouched, for all the other bits, fill the set bits of `v` from right to left in order one by one.
- So the final answer is the “merge” of `x` and `n - 1`.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minEnd(self, n: int, x: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long minEnd(int n, int x) {
        
    }
};
```
