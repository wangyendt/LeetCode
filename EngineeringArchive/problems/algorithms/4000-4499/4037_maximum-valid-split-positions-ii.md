---
id: "4037"
slug: "maximum-valid-split-positions-ii"
difficulty: "Hard"
category: "Algorithms"
tags: ["array","math","enumeration","number-theory"]
ac_rate: 47.96747967479675
likes: 0
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximum-valid-split-positions-ii/"
leetcode_com_url: "https://leetcode.com/problems/maximum-valid-split-positions-ii/"
---

# 4037. 最多有效分割位置 II / Maximum Valid Split Positions II

## 中文题目

给你一个整数数组 `nums`。

你可以从 `nums` 中移除 **至多一个** 元素。记 `arr` 为按原始顺序保留其余元素后得到的数组，`m` 为其长度。

如果 `arr` 的 **分割位置** `i` 满足以下条件，则称其为 **有效的** ：

- `0 <= i < m - 1`，且
- `gcd(arr[0..i]) == gcd(arr[i + 1..m - 1])`。

长度为 1 的数组没有有效的分割位置。

`arr` 的 **得分** 是有效分割位置的数量。

返回 `arr` 的 **最大可能得分** 。

`gcd(a)` 表示数组 `a` 中所有元素的最大公约数。

**示例 1：**

**输入：** nums = \[10,30,15,10\]

**输出：** 2

**解释：**

一种最优解是移除 `nums[2] = 15`。此时 `arr = [10, 30, 10]`。

分割位置如下：

| 分割位置 `i` | `gcd(arr[0..i])` | `gcd(arr[i + 1..m - 1])` |
| --- | --- | --- |
| 0 | 10 | 10 |
| 1 | 10 | 10 |

所有分割位置都是有效的。因此，答案为 2。

**示例 2：**

**输入：** nums = \[2,10,14\]

**输出：** 1

**解释：**

一种最优解是不移除任何元素。此时 `arr = [2, 10, 14]`。

分割位置如下：

| 分割位置 `i` | `gcd(arr[0..i])` | `gcd(arr[i + 1..m - 1])` |
| --- | --- | --- |
| 0 | 2 | 2 |
| 1 | 2 | 14 |

只有下标 0 处的分割位置是有效的。因此，答案为 1。

**示例 3：**

**输入：** nums = \[2,4\]

**输出：** 0

**解释：**

唯一拥有分割位置的剩余数组是 `arr = [2, 4]`。

分割位置如下：

| 分割位置 `i` | `gcd(arr[0..i])` | `gcd(arr[i + 1..m - 1])` |
| --- | --- | --- |
| 0 | 2 | 4 |

没有有效的分割位置。因此，答案为 0。

**提示：**

- `2 <= nums.length <= 105`
- `1 <= nums[i] <= 109`

## English Statement

You are given an integer array `nums`.

You may remove **at most one** element from `nums`. Let `arr` be the array of remaining elements in their original order, and let `m` be its length.

A **split position** `i` of `arr` is **valid** if:

- `0 <= i < m - 1`, and
- `gcd(arr[0..i]) == gcd(arr[i + 1..m - 1])`.

An array of length 1 has no valid split positions.

The **score** of `arr` is the number of valid split positions in it.

Return the **maximum possible score** of `arr`.

Here, `gcd(a)` denotes the **greatest common divisor** of all elements in the array `a`.

**Example 1:**

**Input:** nums = \[10,30,15,10\]

**Output:** 2

**Explanation:**

One optimal solution is to remove `nums[2] = 15`. Then `arr = [10, 30, 10]`.

The split positions are:

| Split Position `i` | `gcd(arr[0..i])` | `gcd(arr[i + 1..m - 1])` |
| --- | --- | --- |
| 0 | 10 | 10 |
| 1 | 10 | 10 |

All split positions are valid. Thus, the answer is 2.

**Example 2:**

**Input:** nums = \[2,10,14\]

**Output:** 1

**Explanation:**

One optimal solution is to not remove any element. Then `arr = [2, 10, 14]`.

The split positions are:

| Split Position `i` | `gcd(arr[0..i])` | `gcd(arr[i + 1..m - 1])` |
| --- | --- | --- |
| 0 | 2 | 2 |
| 1 | 2 | 14 |

Only the split position at index 0 is valid. Thus, the answer is 1.

**Example 3:**

**Input:** nums = \[2,4\]

**Output:** 0

**Explanation:**

The only remaining array that has a split position is `arr = [2, 4]`.

The split positions are:

| Split Position `i` | `gcd(arr[0..i])` | `gcd(arr[i + 1..m - 1])` |
| --- | --- | --- |
| 0 | 2 | 4 |

There are no valid split positions. Thus, the answer is 0.

**Constraints:**

- `2 <= nums.length <= 105`
- `1 <= nums[i] <= 109`​​​​​​​

## Hints

- Precompute prefix and suffix GCDs, and also consider the case where no element is removed. For a fixed removed index `j`, splits entirely to either side of `j` can be expressed using the GCD of two unaffected ranges; if `0 < j < n - 1`, also consider the new split created between `nums[j - 1]` and `nums[j + 1]`.
- Do not examine every split separately for every `j`. As one endpoint of a range moves, its GCD can change only a small number of times: every strict decrease changes it to a proper divisor. Group consecutive split positions having the same GCD and process those groups together.

## Similar Questions

- [最多有效分割位置 I](https://leetcode.cn/problems/maximum-valid-split-positions-i/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def maxValidSplits(self, nums: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maxValidSplits(vector<int>& nums) {
        
    }
};
```
