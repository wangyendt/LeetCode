---
id: "3587"
slug: "minimum-adjacent-swaps-to-alternate-parity"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","array"]
ac_rate: 48.23974396275822
likes: 9
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-adjacent-swaps-to-alternate-parity/"
leetcode_com_url: "https://leetcode.com/problems/minimum-adjacent-swaps-to-alternate-parity/"
---

# 3587. 最小相邻交换至奇偶交替 / Minimum Adjacent Swaps to Alternate Parity

## 中文题目

给你一个由互不相同的整数组成的数组 `nums` 。

在一次操作中，你可以交换任意两个 **相邻** 元素。

在一个排列中，当所有相邻元素的奇偶性交替出现，我们认为该排列是 **有效排列**。这意味着每对相邻元素中一个是偶数，一个是奇数。

请返回将 `nums` 变成任意一种 **有效排列** 所需的最小相邻交换次数。

如果无法重排 `nums` 来获得有效排列，则返回 `-1`。

**示例 1：**

**输入：** nums = \[2,4,6,5,7\]

**输出：**3

**解释：**

将 5 和 6 交换，数组变成 `[2,4,5,6,7]`

将 5 和 4 交换，数组变成 `[2,5,4,6,7]`

将 6 和 7 交换，数组变成 `[2,5,4,7,6]`。此时是一个有效排列。因此答案是 3。

**示例 2：**

**输入：** nums = \[2,4,5,7\]

**输出：** 1

**解释：**

将 4 和 5 交换，数组变成 `[2,5,4,7]`。此时是一个有效排列。因此答案是 1。

**示例 3：**

**输入：** nums = \[1,2,3\]

**输出：** 0

**解释：**

数组已经是有效排列，因此不需要任何操作。

**示例 4：**

**输入：** nums = \[4,5,6,8\]

**输出：**-1

**解释：**

没有任何一种排列可以满足奇偶交替的要求，因此返回 -1。

**提示：**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 109`
- `nums` 中的所有元素都是 **唯一** 的

## English Statement

You are given an array `nums` of **distinct** integers.

In one operation, you can swap any two **adjacent** elements in the array.

An arrangement of the array is considered **valid** if the parity of adjacent elements **alternates**, meaning every pair of neighboring elements consists of one even and one odd number.

Return the **minimum** number of adjacent swaps required to transform `nums` into any valid arrangement.

If it is impossible to rearrange `nums` such that no two adjacent elements have the same parity, return `-1`.

**Example 1:**

**Input:** nums = \[2,4,6,5,7\]

**Output:** 3

**Explanation:**

Swapping 5 and 6, the array becomes `[2,4,5,6,7]`

Swapping 5 and 4, the array becomes `[2,5,4,6,7]`

Swapping 6 and 7, the array becomes `[2,5,4,7,6]`. The array is now a valid arrangement. Thus, the answer is 3.

**Example 2:**

**Input:** nums = \[2,4,5,7\]

**Output:** 1

**Explanation:**

By swapping 4 and 5, the array becomes `[2,5,4,7]`, which is a valid arrangement. Thus, the answer is 1.

**Example 3:**

**Input:** nums = \[1,2,3\]

**Output:** 0

**Explanation:**

The array is already a valid arrangement. Thus, no operations are needed.

**Example 4:**

**Input:** nums = \[4,5,6,8\]

**Output:** -1

**Explanation:**

No valid arrangement is possible. Thus, the answer is -1.

**Constraints:**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 109`
- All elements in `nums` are **distinct**.

## Hints

- Compute `evenCnt` and `oddCnt` in `nums`. If abs(evenCnt - oddCnt) > 1, return -1 immediately.
- Let `n` = len(nums). You’ll try at most two target parity‐patterns: one starting with even at index 0, one with odd at index 0.
- If `n` is odd, only the pattern whose starting parity matches the larger of `evenCnt` or `oddCnt` is feasible. If `n` is even, both starting‐even and starting‐odd patterns are possible—compute both and take the minimum.
- For a given target pattern, collect the indices of all even elements in `nums` (or odd elements) and the indices where an even (or odd) should go in the pattern.
- The minimum adjacent‐swap cost to align those elements is the sum of absolute differences between each element’s current index and its target index.
- Return the smallest cost over valid patterns.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minSwaps(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minSwaps(vector<int>& nums) {
        
    }
};
```
