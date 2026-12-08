---
id: "2032"
slug: "two-out-of-three"
difficulty: "Easy"
category: "Algorithms"
tags: ["bit-manipulation","array","hash-table"]
ac_rate: 73.38343815105435
likes: 92
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/two-out-of-three/"
leetcode_com_url: "https://leetcode.com/problems/two-out-of-three/"
---

# 2032. 至少在两个数组中出现的值 / Two Out of Three

## 中文题目

给你三个整数数组 `nums1`、`nums2` 和 `nums3` ，请你构造并返回一个 **元素各不相同的** 数组，且由 **至少** 在 **两个** 数组中出现的所有值组成*。*数组中的元素可以按 **任意** 顺序排列。

**示例 1：**

```
输入：nums1 = [1,1,3,2], nums2 = [2,3], nums3 = [3]
输出：[3,2]
解释：至少在两个数组中出现的所有值为：
- 3 ，在全部三个数组中都出现过。
- 2 ，在数组 nums1 和 nums2 中出现过。
```

**示例 2：**

```
输入：nums1 = [3,1], nums2 = [2,3], nums3 = [1,2]
输出：[2,3,1]
解释：至少在两个数组中出现的所有值为：
- 2 ，在数组 nums2 和 nums3 中出现过。
- 3 ，在数组 nums1 和 nums2 中出现过。
- 1 ，在数组 nums1 和 nums3 中出现过。
```

**示例 3：**

```
输入：nums1 = [1,2,2], nums2 = [4,3,3], nums3 = [5]
输出：[]
解释：不存在至少在两个数组中出现的值。
```

**提示：**

- `1 <= nums1.length, nums2.length, nums3.length <= 100`
- `1 <= nums1[i], nums2[j], nums3[k] <= 100`

## English Statement

Given three integer arrays `nums1`, `nums2`, and `nums3`, return *a **distinct** array containing all the values that are present in **at least two** out of the three arrays. You may return the values in **any** order*.

**Example 1:**

```
Input: nums1 = [1,1,3,2], nums2 = [2,3], nums3 = [3]
Output: [3,2]
Explanation: The values that are present in at least two arrays are:
- 3, in all three arrays.
- 2, in nums1 and nums2.
```

**Example 2:**

```
Input: nums1 = [3,1], nums2 = [2,3], nums3 = [1,2]
Output: [2,3,1]
Explanation: The values that are present in at least two arrays are:
- 2, in nums2 and nums3.
- 3, in nums1 and nums2.
- 1, in nums1 and nums3.
```

**Example 3:**

```
Input: nums1 = [1,2,2], nums2 = [4,3,3], nums3 = [5]
Output: []
Explanation: No value is present in at least two arrays.
```

**Constraints:**

- `1 <= nums1.length, nums2.length, nums3.length <= 100`
- `1 <= nums1[i], nums2[j], nums3[k] <= 100`

## Hints

- What data structure can we use to help us quickly find whether an element belongs in an array?
- Can we count the frequencies of the elements in each array?

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def twoOutOfThree(self, nums1: List[int], nums2: List[int], nums3: List[int]) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> twoOutOfThree(vector<int>& nums1, vector<int>& nums2, vector<int>& nums3) {
        
    }
};
```
