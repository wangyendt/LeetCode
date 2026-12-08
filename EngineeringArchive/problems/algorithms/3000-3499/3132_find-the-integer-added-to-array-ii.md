---
id: "3132"
slug: "find-the-integer-added-to-array-ii"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","two-pointers","enumeration","sorting"]
ac_rate: 51.35033091991294
likes: 60
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-the-integer-added-to-array-ii/"
leetcode_com_url: "https://leetcode.com/problems/find-the-integer-added-to-array-ii/"
---

# 3132. 找出与数组相加的整数 II / Find the Integer Added to Array II

## 中文题目

给你两个整数数组 `nums1` 和 `nums2`。

如果 `nums1` 中存在两个元素，移除这两个元素并将 `x` 加到 `nums1` 剩余的所有元素上（如果 `x` 是负数，则减去 `x`），得到的数组与 `nums2` 相等，则称 `nums2` 可以从 `nums1` 通过一个整数 `x` 到达。当两个数组包含相同的整数且频率相同时，它们被认为是 **相等** 的。

返回能够实现数组相等的 **最小** 整数 `x` 。

保证 `nums1` 至少可以通过一个 `x` 到达 `nums2`。

**示例 1:**

**输入：**nums1 = \[4,20,16,12,8\], nums2 = \[14,18,10\]

**输出：**-2

**解释：**

移除 `nums1` 中下标为 `[0,4]` 的两个元素，并且每个元素与 `-2` 相加后，`nums1` 变为 `[18,14,10]` ，与 `nums2` 相等。

**示例 2:**

**输入：**nums1 = \[3,5,5,3\], nums2 = \[7,7\]

**输出：**2

**解释：**

移除 `nums1` 中下标为 `[0,3]` 的两个元素，并且每个元素与 `2` 相加后，`nums1` 变为 `[7,7]` ，与 `nums2` 相等。

**提示：**

- `3 <= nums1.length <= 200`
- `nums2.length == nums1.length - 2`
- `0 <= nums1[i], nums2[i] <= 1000`
- 保证 `nums1` 至少可以通过一个 `x` 到达 `nums2`。

## English Statement

You are given two integer arrays `nums1` and `nums2`.

We say that `nums2` is reachable from `nums1` with an integer `x` if there exist two elements in `nums1` that, when removed, and `x` is added to all the remaining elements of `nums1` (or subtracted in the case of a negative `x`), the resulting array becomes equal to `nums2`. Two arrays are considered **equal** when they contain the same integers with the same frequencies.

Return the **minimum** possible integer `x` that makes `nums2` reachable from `nums1`.

It is guaranteed that `nums2` is reachable from `nums1` with at least one `x`.

**Example 1:**

**Input:** nums1 = \[4,20,16,12,8\], nums2 = \[14,18,10\]

**Output:** -2

**Explanation:**

After removing elements at indices `[0,4]` and adding -2, `nums1` becomes `[18,14,10]`.

**Example 2:**

**Input:** nums1 = \[3,5,5,3\], nums2 = \[7,7\]

**Output:** 2

**Explanation:**

After removing elements at indices `[0,3]` and adding 2, `nums1` becomes `[7,7]`.

**Constraints:**

- `3 <= nums1.length <= 200`
- `nums2.length == nums1.length - 2`
- `0 <= nums1[i], nums2[i] <= 1000`
- It is guaranteed that `nums2` is reachable from `nums1` with at least one `x`.

## Hints

- Try all possibilities to remove 2 elements from `nums1`.
- `x` should be equal to `min(nums2) - min(nums1)`, check it naively.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minimumAddedInteger(self, nums1: List[int], nums2: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minimumAddedInteger(vector<int>& nums1, vector<int>& nums2) {
        
    }
};
```
