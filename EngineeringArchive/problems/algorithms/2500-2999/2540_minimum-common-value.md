---
id: "2540"
slug: "minimum-common-value"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","hash-table","two-pointers","binary-search"]
ac_rate: 62.73761956653348
likes: 49
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/minimum-common-value/"
leetcode_com_url: "https://leetcode.com/problems/minimum-common-value/"
---

# 2540. 最小公共值 / Minimum Common Value

## 中文题目

给你两个整数数组 `nums1` 和 `nums2` ，它们已经按非降序排序，请你返回两个数组的 **最小公共整数** 。如果两个数组 `nums1` 和 `nums2` 没有公共整数，请你返回 `-1` 。

如果一个整数在两个数组中都 **至少出现一次** ，那么这个整数是数组 `nums1` 和 `nums2` **公共** 的。

**示例 1：**

```
输入：nums1 = [1,2,3], nums2 = [2,4]
输出：2
解释：两个数组的最小公共元素是 2 ，所以我们返回 2 。
```

**示例 2：**

```
输入：nums1 = [1,2,3,6], nums2 = [2,3,4,5]
输出：2
解释：两个数组中的公共元素是 2 和 3 ，2 是较小值，所以返回 2 。
```

**提示：**

- `1 <= nums1.length, nums2.length <= 105`
- `1 <= nums1[i], nums2[j] <= 109`
- `nums1` 和 `nums2` 都是 **非降序** 的。

## English Statement

Given two integer arrays `nums1` and `nums2`, sorted in non-decreasing order, return *the **minimum integer common** to both arrays*. If there is no common integer amongst `nums1` and `nums2`, return `-1`.

Note that an integer is said to be **common** to `nums1` and `nums2` if both arrays have **at least one** occurrence of that integer.

**Example 1:**

```
Input: nums1 = [1,2,3], nums2 = [2,4]
Output: 2
Explanation: The smallest element common to both arrays is 2, so we return 2.
```

**Example 2:**

```
Input: nums1 = [1,2,3,6], nums2 = [2,3,4,5]
Output: 2
Explanation: There are two common elements in the array 2 and 3 out of which 2 is the smallest, so 2 is returned.
```

**Constraints:**

- `1 <= nums1.length, nums2.length <= 105`
- `1 <= nums1[i], nums2[j] <= 109`
- Both `nums1` and `nums2` are sorted in **non-decreasing** order.

## Hints

- Try to use a set.
- Otherwise, try to use a two-pointer approach.

## Similar Questions

- [两个数组的交集](https://leetcode.cn/problems/intersection-of-two-arrays/) (Easy)
- [两个数组的交集 II](https://leetcode.cn/problems/intersection-of-two-arrays-ii/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def getCommon(self, nums1: List[int], nums2: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int getCommon(vector<int>& nums1, vector<int>& nums2) {
        
    }
};
```
