---
id: "2918"
slug: "minimum-equal-sum-of-two-arrays-after-replacing-zeros"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","array"]
ac_rate: 48.72852870952039
likes: 47
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-equal-sum-of-two-arrays-after-replacing-zeros/"
leetcode_com_url: "https://leetcode.com/problems/minimum-equal-sum-of-two-arrays-after-replacing-zeros/"
---

# 2918. 数组的最小相等和 / Minimum Equal Sum of Two Arrays After Replacing Zeros

## 中文题目

给你两个由正整数和 `0` 组成的数组 `nums1` 和 `nums2` 。

你必须将两个数组中的 **所有** `0` 替换为 **严格** 正整数，并且满足两个数组中所有元素的和 **相等** 。

返回 **最小** 相等和 ，如果无法使两数组相等，则返回 `-1` 。

**示例 1：**

```
输入：nums1 = [3,2,0,1,0], nums2 = [6,5,0]
输出：12
解释：可以按下述方式替换数组中的 0 ：
- 用 2 和 4 替换 nums1 中的两个 0 。得到 nums1 = [3,2,2,1,4] 。
- 用 1 替换 nums2 中的一个 0 。得到 nums2 = [6,5,1] 。
两个数组的元素和相等，都等于 12 。可以证明这是可以获得的最小相等和。
```

**示例 2：**

```
输入：nums1 = [2,0,2,0], nums2 = [1,4]
输出：-1
解释：无法使两个数组的和相等。
```

**提示：**

- `1 <= nums1.length, nums2.length <= 105`
- `0 <= nums1[i], nums2[i] <= 106`

## English Statement

You are given two arrays `nums1` and `nums2` consisting of positive integers.

You have to replace **all** the `0`'s in both arrays with **strictly** positive integers such that the sum of elements of both arrays becomes **equal**.

Return *the **minimum** equal sum you can obtain, or* `-1` *if it is impossible*.

**Example 1:**

```
Input: nums1 = [3,2,0,1,0], nums2 = [6,5,0]
Output: 12
Explanation: We can replace 0's in the following way:
- Replace the two 0's in nums1 with the values 2 and 4. The resulting array is nums1 = [3,2,2,1,4].
- Replace the 0 in nums2 with the value 1. The resulting array is nums2 = [6,5,1].
Both arrays have an equal sum of 12. It can be shown that it is the minimum sum we can obtain.
```

**Example 2:**

```
Input: nums1 = [2,0,2,0], nums2 = [1,4]
Output: -1
Explanation: It is impossible to make the sum of both arrays equal.
```

**Constraints:**

- `1 <= nums1.length, nums2.length <= 105`
- `0 <= nums1[i], nums2[i] <= 106`

## Hints

- Consider we replace all the 0’s with 1’s on both arrays, the answer will be `-1` if there was no `0` in the array with the smaller sum of elements.
- Otherwise, how can you update the value of exactly one of these `1`’s to make the sum of the two arrays equal?

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minSum(self, nums1: List[int], nums2: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long minSum(vector<int>& nums1, vector<int>& nums2) {
        
    }
};
```
