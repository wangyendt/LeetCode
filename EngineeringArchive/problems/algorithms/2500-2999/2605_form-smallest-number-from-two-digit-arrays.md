---
id: "2605"
slug: "form-smallest-number-from-two-digit-arrays"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","hash-table","enumeration"]
ac_rate: 66.68615548638935
likes: 101
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/form-smallest-number-from-two-digit-arrays/"
leetcode_com_url: "https://leetcode.com/problems/form-smallest-number-from-two-digit-arrays/"
---

# 2605. 从两个数字数组里生成最小数字 / Form Smallest Number From Two Digit Arrays

## 中文题目

给你两个只包含 1 到 9 之间数字的数组 `nums1` 和 `nums2` ，每个数组中的元素 **互不相同** ，请你返回 **最小** 的数字，两个数组都 **至少** 包含这个数字的某个数位。

**示例 1：**

```
输入：nums1 = [4,1,3], nums2 = [5,7]
输出：15
解释：数字 15 的数位 1 在 nums1 中出现，数位 5 在 nums2 中出现。15 是我们能得到的最小数字。
```

**示例 2：**

```
输入：nums1 = [3,5,2,6], nums2 = [3,1,7]
输出：3
解释：数字 3 的数位 3 在两个数组中都出现了。
```

**提示：**

- `1 <= nums1.length, nums2.length <= 9`
- `1 <= nums1[i], nums2[i] <= 9`
- 每个数组中，元素 **互不相同** 。

## English Statement

Given two arrays of **unique** digits `nums1` and `nums2`, return *the **smallest** number that contains **at least** one digit from each array*.

**Example 1:**

```
Input: nums1 = [4,1,3], nums2 = [5,7]
Output: 15
Explanation: The number 15 contains the digit 1 from nums1 and the digit 5 from nums2. It can be proven that 15 is the smallest number we can have.
```

**Example 2:**

```
Input: nums1 = [3,5,2,6], nums2 = [3,1,7]
Output: 3
Explanation: The number 3 contains the digit 3 which exists in both arrays.
```

**Constraints:**

- `1 <= nums1.length, nums2.length <= 9`
- `1 <= nums1[i], nums2[i] <= 9`
- All digits in each array are **unique**.

## Hints

- How many digits will the resulting number have at most?
- The resulting number will have either one or two digits. Try to find when each case is possible.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minNumber(self, nums1: List[int], nums2: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minNumber(vector<int>& nums1, vector<int>& nums2) {
        
    }
};
```
