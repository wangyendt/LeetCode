---
id: "4011"
slug: "count-subarrays-with-even-odd-ratio-i"
difficulty: "Medium"
category: "Algorithms"
tags: ["binary-indexed-tree","segment-tree","array","divide-and-conquer","prefix-sum","merge-sort"]
ac_rate: 77.91321306679669
likes: 1
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-subarrays-with-even-odd-ratio-i/"
leetcode_com_url: "https://leetcode.com/problems/count-subarrays-with-even-odd-ratio-i/"
---

# 4011. 按奇偶比统计子数组 I / Count Subarrays With Even Odd Ratio I

## 中文题目

给你一个整数数组 `nums`，以及两个整数 `a` 和 `b`。

对于一个 **子数组** ，定义：

- `x` 表示其中偶数元素的数量。
- `y` 表示其中奇数元素的数量。

子数组中偶数与奇数的比例定义为 `x / y`，其中该比例按照精确的有理数值进行比较。

如果一个子数组满足以下条件，则称其为 **有效子数组** ：

- `y > 0`，并且
- `x / y <= a / b`。

返回 `nums` 中有效子数组的数量。

**子数组** 是数组中一个连续的 **非空** 元素序列。

**示例 1：**

**输入：** nums = \[1,2,1,2\], a = 3, b = 2

**输出：** 7

**解释：**

以下子数组是有效的：

| 子数组 | 元素 | 偶数数量 | 奇数数量 | 比例 |
| --- | --- | --- | --- | --- |
| `nums[0..0]` | `[1]` | 0 | 1 | `0 / 1` |
| `nums[0..1]` | `[1, 2]` | 1 | 1 | `1 / 1` |
| `nums[0..2]` | `[1, 2, 1]` | 1 | 2 | `1 / 2` |
| `nums[0..3]` | `[1, 2, 1, 2]` | 2 | 2 | `2 / 2` |
| `nums[1..2]` | `[2, 1]` | 1 | 1 | `1 / 1` |
| `nums[2..2]` | `[1]` | 0 | 1 | `0 / 1` |
| `nums[2..3]` | `[1, 2]` | 1 | 1 | `1 / 1` |

因此，有效子数组的数量为 7。

**示例 2：**

**输入：** nums = \[2,2,1\], a = 2, b = 1

**输出：** 3

**解释：**

以下子数组是有效的：

| 子数组 | 元素 | 偶数数量 | 奇数数量 | 比例 |
| --- | --- | --- | --- | --- |
| `nums[0..2]` | `[2,2,1]` | 2 | 1 | `2 / 1` |
| `nums[1..2]` | `[2,1]` | 1 | 1 | `1 / 1` |
| `nums[2..2]` | `[1]` | 0 | 1 | `0 / 1` |

因此，有效子数组的数量为 3。

**示例 3：**

**输入：** nums = \[2,2,2\], a = 1, b = 1

**输出：** 0

**解释：**

每个子数组中的奇数数量都为 0，因此没有子数组满足条件。

**提示：**

- `1 <= nums.length <= 1000`
- `1 <= nums[i] <= 1000`
- `1 <= a, b <= 1000`

## English Statement

You are given an integer array `nums` and two integers `a` and `b`.

For a subarray, let:

- `x` be the number of even elements.
- `y` be the number of odd elements.

The ratio of even to odd elements in a subarray is defined as `x / y`, where ratios are compared by their exact rational values.

A subarray is considered **valid** if:

- `y > 0`, and
- `x / y <= a / b`.

Return the number of valid subarrays in `nums`.

**Example 1:**

**Input:** nums = \[1,2,1,2\], a = 3, b = 2

**Output:** 7

**Explanation:**

The following are the valid subarrays:

| Subarray | Values | Even Count | Odd Count | Ratio |
| --- | --- | --- | --- | --- |
| `nums[0..0]` | `[1]` | 0 | 1 | `0 / 1` |
| `nums[0..1]` | `[1, 2]` | 1 | 1 | `1 / 1` |
| `nums[0..2]` | `[1, 2, 1]` | 1 | 2 | `1 / 2` |
| `nums[0..3]` | `[1, 2, 1, 2]` | 2 | 2 | `2 / 2` |
| `nums[1..2]` | `[2, 1]` | 1 | 1 | `1 / 1` |
| `nums[2..2]` | `[1]` | 0 | 1 | `0 / 1` |
| `nums[2..3]` | `[1, 2]` | 1 | 1 | `1 / 1` |

Thus, the number of valid subarrays is 7.

**Example 2:**

**Input:** nums = \[2,2,1\], a = 2, b = 1

**Output:** 3

**Explanation:**

The following are the valid subarrays:

| Subarray | Values | Even Count | Odd Count | Ratio |
| --- | --- | --- | --- | --- |
| `nums[0..2]` | `[2, 2, 1]` | 2 | 1 | `2 / 1` |
| `nums[1..2]` | `[2, 1]` | 1 | 1 | `1 / 1` |
| `nums[2..2]` | `[1]` | 0 | 1 | `0 / 1` |

Thus, the number of valid subarrays is 3.

**Example 3:**

**Input:** nums = \[2,2,2\], a = 1, b = 1

**Output:** 0

**Explanation:**

Every subarray contains 0 odd numbers, so no subarray is valid.

**Constraints:**

- `1 <= nums.length <= 1000`
- `1 <= nums[i] <= 1000`
- `1 <= a, b <= 1000`

## Hints

- Fix the left endpoint and extend the right endpoint while maintaining the numbers of even and odd elements.
- A subarray with `y > 0` is valid exactly when `b * x <= a * y`. Use this comparison instead of floating-point division.

## Similar Questions

- [按奇偶比统计子数组 II](https://leetcode.cn/problems/count-subarrays-with-even-odd-ratio-ii/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def countRatioSubarrays(self, nums: list[int], a: int, b: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int countRatioSubarrays(vector<int>& nums, int a, int b) {
        
    }
};
```
