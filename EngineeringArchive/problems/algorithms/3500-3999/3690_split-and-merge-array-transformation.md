---
id: "3690"
slug: "split-and-merge-array-transformation"
difficulty: "Medium"
category: "Algorithms"
tags: []
ac_rate: 64.53072891853263
likes: 18
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/split-and-merge-array-transformation/"
leetcode_com_url: "https://leetcode.com/problems/split-and-merge-array-transformation/"
---

# 3690. 拆分合并数组 / Split and Merge Array Transformation

## 中文题目

给你两个长度为 `n` 的整数数组 `nums1` 和 `nums2`。你可以对 `nums1` 执行任意次下述的 **拆分合并操作**：

1. 选择一个子数组 `nums1[L..R]`。
2. 移除该子数组，留下前缀 `nums1[0..L-1]`（如果 `L = 0` 则为空）和后缀 `nums1[R+1..n-1]`（如果 `R = n - 1` 则为空）。
3. 将移除的子数组（按原顺序）重新插入到剩余数组的 **任意** 位置（即，在任意两个元素之间、最开始或最后面）。

返回将 `nums1` 转换为 `nums2` 所需的 **最少****拆分合并操作** 次数。

**示例 1:**

**输入:** nums1 = \[3,1,2\], nums2 = \[1,2,3\]

**输出:** 1

**解释:**

- 拆分出子数组 `[3]` (`L = 0`, `R = 0`)；剩余数组为 `[1,2]`。
- 将 `[3]` 插入到末尾；数组变为 `[1,2,3]`。

**示例 2:**

**输入:** nums1 = \[1,1,2,3,4,5\], nums2 = \[5,4,3,2,1,1\]

**输出:** 3

**解释:**

- 移除下标 `0 - 2` 处的 `[1,1,2]`；剩余 `[3,4,5]`；将 `[1,1,2]` 插入到位置 `2`，得到 `[3,4,1,1,2,5]`。
- 移除下标 `1 - 3` 处的 `[4,1,1]`；剩余 `[3,2,5]`；将 `[4,1,1]` 插入到位置 `3`，得到 `[3,2,5,4,1,1]`。
- 移除下标 `0 - 1` 处的 `[3,2]`；剩余 `[5,4,1,1]`；将 `[3,2]` 插入到位置 `2`，得到 `[5,4,3,2,1,1]`。

**提示:**

- `2 <= n == nums1.length == nums2.length <= 6`
- `-105 <= nums1[i], nums2[i] <= 105`
- `nums2` 是 `nums1` 的一个 **排列**。

## English Statement

You are given two integer arrays `nums1` and `nums2`, each of length `n`. You may perform the following **split-and-merge operation** on `nums1` any number of times:

1. Choose a subarray `nums1[L..R]`.
2. Remove that subarray, leaving the prefix `nums1[0..L-1]` (empty if `L = 0`) and the suffix `nums1[R+1..n-1]` (empty if `R = n - 1`).
3. Re-insert the removed subarray (in its original order) at **any** position in the remaining array (i.e., between any two elements, at the very start, or at the very end).

Return the **minimum** number of **split-and-merge operations** needed to transform `nums1` into `nums2`.

**Example 1:**

**Input:** nums1 = \[3,1,2\], nums2 = \[1,2,3\]

**Output:** 1

**Explanation:**

- Split out the subarray `[3]` (`L = 0`, `R = 0`); the remaining array is `[1,2]`.
- Insert `[3]` at the end; the array becomes `[1,2,3]`.

**Example 2:**

**Input:** nums1 = \[1,1,2,3,4,5\], nums2 = \[5,4,3,2,1,1\]

**Output:** 3

**Explanation:**

- Remove `[1,1,2]` at indices `0 - 2`; remaining is `[3,4,5]`; insert `[1,1,2]` at position `2`, resulting in `[3,4,1,1,2,5]`.
- Remove `[4,1,1]` at indices `1 - 3`; remaining is `[3,2,5]`; insert `[4,1,1]` at position `3`, resulting in `[3,2,5,4,1,1]`.
- Remove `[3,2]` at indices `0 - 1`; remaining is `[5,4,1,1]`; insert `[3,2]` at position `2`, resulting in `[5,4,3,2,1,1]`.

**Constraints:**

- `2 <= n == nums1.length == nums2.length <= 6`
- `-105 <= nums1[i], nums2[i] <= 105`
- `nums2` is a **permutation** of `nums1`.

## Hints

- Use `BFS` over the space of array states, starting from `nums1` and aiming for `nums2`.
- Represent each state as an array (or tuple) and enqueue it alongside its current operation count.
- Maintain a visited set (e.g. a hash set or dictionary keyed by the state) to avoid revisiting the same configuration.
- For each dequeued state, generate all possible "split-and-merge" successors by choosing every valid subarray `[L..R]`, removing it, and inserting it at every possible position.
- Stop as soon as you dequeue `nums2`, and return its associated operation count.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minSplitMerge(self, nums1: List[int], nums2: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minSplitMerge(vector<int>& nums1, vector<int>& nums2) {
        
    }
};
```
