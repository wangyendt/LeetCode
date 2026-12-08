---
id: "3994"
slug: "minimum-adjacent-swaps-to-partition-array"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","array"]
ac_rate: 68.02168021680217
likes: 1
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-adjacent-swaps-to-partition-array/"
leetcode_com_url: "https://leetcode.com/problems/minimum-adjacent-swaps-to-partition-array/"
---

# 3994. 划分数组的最少相邻交换次数 / Minimum Adjacent Swaps to Partition Array

## 中文题目

给你一个整数数组 `nums` 和两个整数 `a` 和 `b`，满足 `a < b`。

如果一个数组可以按顺序分成三个 **连续** 的部分，并且满足以下条件，则称其为 **好数组**：

- 第一部分中的每个元素都 **小于** `a`。
- 第二部分中的每个元素都 **在** 闭区间 `[a, b]` 内。
- 第三部分中的每个元素都 **大于** `b`。

这三个部分中的任意一个都 **可以** 为空。

在一次 **相邻交换** 中，你可以交换 `nums` 的两个 **相邻** 元素。

返回使 `nums` 成为好数组所需的 **最少** 相邻交换次数。由于答案可能非常大，请将其对 `109 + 7` **取余** 后返回。

**示例 1：**

**输入：** nums = \[1,3,2,4,5,6\], a = 3, b = 4

**输出：** 1

**解释：**

- 交换 `nums[1]` 和 `nums[2]`。数组变为 `[1, 2, 3, 4, 5, 6]`。
- 这个数组是好数组，因为它可以分为 `[1, 2]`、`[3, 4]` 和 `[5, 6]`。

**示例 2：**

**输入：** nums = \[9,7,5,3\], a = 4, b = 8

**输出：** 5

**解释：**

一种最佳交换序列如下：

- 交换 `nums[2]` 和 `nums[3]`。数组变为 `[9, 7, 3, 5]`。
- 交换 `nums[1]` 和 `nums[2]`。数组变为 `[9, 3, 7, 5]`。
- 交换 `nums[0]` 和 `nums[1]`。数组变为 `[3, 9, 7, 5]`。
- 交换 `nums[1]` 和 `nums[2]`。数组变为 `[3, 7, 9, 5]`。
- 交换 `nums[2]` 和 `nums[3]`。数组变为 `[3, 7, 5, 9]`。
- 这个数组是好数组，因为它可以分为 `[3]`、`[7, 5]` 和 `[9]`。

**示例 3：**

**输入：** nums = \[3,7,5,9\], a = 4, b = 8

**输出：** 0

**解释：**

该数组已经是好数组。不需要交换。

**提示：**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 109`
- `1 <= a < b <= 109`

## English Statement

You are given an integer array `nums` and two integers `a` and `b` such that `a < b`.

An array is called **good** if it can be split into three **contiguous** parts, in this order, such that:

- Every element in the first part is **less than** `a`.
- Every element in the second part is **in** the range `[a, b]` inclusive.
- Every element in the third part is **greater than** `b`.

Any of the three parts **may be** empty.

In one **adjacent swap**, you may swap two **neighboring** elements of `nums`.

Return the **minimum number** of adjacent swaps required to make `nums` good. Since the answer may be very large, return it **modulo** `109 + 7`.

**Example 1:**

**Input:** nums = \[1,3,2,4,5,6\], a = 3, b = 4

**Output:** 1

**Explanation:**

- Swap `nums[1]` and `nums[2]`. The array becomes `[1, 2, 3, 4, 5, 6]`.
- This array is good because it can be split into `[1, 2]`, `[3, 4]`, and `[5, 6]`.

**Example 2:**

**Input:** nums = \[9,7,5,3\], a = 4, b = 8

**Output:** 5

**Explanation:**

One sequence of optimal swaps is as follows:

- Swap `nums[2]` and `nums[3]`. The array becomes `[9, 7, 3, 5]`.
- Swap `nums[1]` and `nums[2]`. The array becomes `[9, 3, 7, 5]`.
- Swap `nums[0]` and `nums[1]`. The array becomes `[3, 9, 7, 5]`.
- Swap `nums[1]` and `nums[2]`. The array becomes `[3, 7, 9, 5]`.
- Swap `nums[2]` and `nums[3]`. The array becomes `[3, 7, 5, 9]`.
- This array is good because it can be split into `[3]`, `[7, 5]`, and `[9]`.

**Example 3:**

**Input:** nums = \[3,7,5,9\], a = 4, b = 8

**Output:** 0

**Explanation:**

The array is already good. No swaps are needed.

**Constraints:**

- `1 <= nums.length <= 105`
- `​​​​​​​1 <= nums[i] <= 109`
- `1 <= a < b <= 109​​​​​​​`

## Hints

- Replace each element with its group number: `0` if it is less than `a`, `1` if it is in the range `[a, b]`, and `2` if it is greater than `b`.
- After this replacement, the goal is to make the array sorted in non-decreasing order.
- With adjacent swaps, the minimum number of swaps needed is the number of inversions in this group array.
- Since there are only three possible group values, scan from left to right and count how many previous values are greater than the current value.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minAdjacentSwaps(self, nums: list[int], a: int, b: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minAdjacentSwaps(vector<int>& nums, int a, int b) {
        
    }
};
```
