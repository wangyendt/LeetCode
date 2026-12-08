---
id: "2541"
slug: "minimum-operations-to-make-array-equal-ii"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","array","math"]
ac_rate: 33.65978416817416
likes: 12
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/minimum-operations-to-make-array-equal-ii/"
leetcode_com_url: "https://leetcode.com/problems/minimum-operations-to-make-array-equal-ii/"
---

# 2541. 使数组中所有元素相等的最小操作数 II / Minimum Operations to Make Array Equal II

## 中文题目

给你两个整数数组 `nums1` 和 `nums2` ，两个数组长度都是 `n` ，再给你一个整数 `k` 。你可以对数组 `nums1` 进行以下操作：

- 选择两个下标 `i` 和 `j` ，将 `nums1[i]` 增加 `k` ，将 `nums1[j]` 减少 `k` 。换言之，`nums1[i] = nums1[i] + k` 且 `nums1[j] = nums1[j] - k` 。

如果对于所有满足 `0 <= i < n` 都有 `num1[i] == nums2[i]` ，那么我们称 `nums1` **等于** `nums2` 。

请你返回使 `nums1` 等于 `nums2` 的 **最少** 操作数。如果没办法让它们相等，请你返回 `-1` 。

**示例 1：**

```
输入：nums1 = [4,3,1,4], nums2 = [1,3,7,1], k = 3
输出：2
解释：我们可以通过 2 个操作将 nums1 变成 nums2 。
第 1 个操作：i = 2 ，j = 0 。操作后得到 nums1 = [1,3,4,4] 。
第 2 个操作：i = 2 ，j = 3 。操作后得到 nums1 = [1,3,7,1] 。
无法用更少操作使两个数组相等。
```

**示例 2：**

```
输入：nums1 = [3,8,5,2], nums2 = [2,4,1,6], k = 1
输出：-1
解释：无法使两个数组相等。
```

**提示：**

- `n == nums1.length == nums2.length`
- `2 <= n <= 105`
- `0 <= nums1[i], nums2[j] <= 109`
- `0 <= k <= 105`

## English Statement

You are given two integer arrays `nums1` and `nums2` of equal length `n` and an integer `k`. You can perform the following operation on `nums1`:

- Choose two indexes `i` and `j` and increment `nums1[i]` by `k` and decrement `nums1[j]` by `k`. In other words, `nums1[i] = nums1[i] + k` and `nums1[j] = nums1[j] - k`.

`nums1` is said to be **equal** to `nums2` if for all indices `i` such that `0 <= i < n`, `nums1[i] == nums2[i]`.

Return *the **minimum** number of operations required to make* `nums1` *equal to* `nums2`. If it is impossible to make them equal, return `-1`.

**Example 1:**

```
Input: nums1 = [4,3,1,4], nums2 = [1,3,7,1], k = 3
Output: 2
Explanation: In 2 operations, we can transform nums1 to nums2.
1st operation: i = 2, j = 0. After applying the operation, nums1 = [1,3,4,4].
2nd operation: i = 2, j = 3. After applying the operation, nums1 = [1,3,7,1].
One can prove that it is impossible to make arrays equal in fewer operations.
```

**Example 2:**

```
Input: nums1 = [3,8,5,2], nums2 = [2,4,1,6], k = 1
Output: -1
Explanation: It can be proved that it is impossible to make the two arrays equal.
```

**Constraints:**

- `n == nums1.length == nums2.length`
- `2 <= n <= 105`
- `0 <= nums1[i], nums2[j] <= 109`
- `0 <= k <= 105`

## Hints

- What are the cases for which we cannot make nums1 == nums2?
- For minimum moves, if nums1\[i\] < nums2\[i\], then we should never decrement nums1\[i\]. If nums1\[i\] > nums2\[i\], then we should never increment nums1\[i\].

## Similar Questions

- [使数组中所有元素相等的最小操作数](https://leetcode.cn/problems/minimum-operations-to-make-array-equal/) (Medium)
- [使数组相似的最少操作次数](https://leetcode.cn/problems/minimum-number-of-operations-to-make-arrays-similar/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def minOperations(self, nums1: list[int], nums2: list[int], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long minOperations(vector<int>& nums1, vector<int>& nums2, int k) {
        
    }
};
```
