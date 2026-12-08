---
id: "3131"
slug: "find-the-integer-added-to-array-i"
difficulty: "Easy"
category: "Algorithms"
tags: ["array"]
ac_rate: 82.86151491966335
likes: 34
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-the-integer-added-to-array-i/"
leetcode_com_url: "https://leetcode.com/problems/find-the-integer-added-to-array-i/"
---

# 3131. 找出与数组相加的整数 I / Find the Integer Added to Array I

## 中文题目

给你两个长度相等的数组 `nums1` 和 `nums2`。

数组 `nums1` 中的每个元素都与变量 `x` 所表示的整数相加。如果 `x` 为负数，则表现为元素值的减少。

在与 `x` 相加后，`nums1` 和 `nums2` **相等** 。当两个数组中包含相同的整数，并且这些整数出现的频次相同时，两个数组 **相等** 。

返回整数 `x` 。

**示例 1:**

**输入：**nums1 = \[2,6,4\], nums2 = \[9,7,5\]

**输出：**3

**解释：**

与 3 相加后，`nums1` 和 `nums2` 相等。

**示例 2:**

**输入：**nums1 = \[10\], nums2 = \[5\]

**输出：**-5

**解释：**

与 `-5` 相加后，`nums1` 和 `nums2` 相等。

**示例 3:**

**输入：**nums1 = \[1,1,1,1\], nums2 = \[1,1,1,1\]

**输出：**0

**解释：**

与 0 相加后，`nums1` 和 `nums2` 相等。

**提示：**

- `1 <= nums1.length == nums2.length <= 100`
- `0 <= nums1[i], nums2[i] <= 1000`
- 测试用例以这样的方式生成：存在一个整数 `x`，使得 `nums1` 中的每个元素都与 `x` 相加后，`nums1` 与 `nums2` 相等。

## English Statement

You are given two arrays of equal length, `nums1` and `nums2`.

Each element in `nums1` has been increased (or decreased in the case of negative) by an integer, represented by the variable `x`.

As a result, `nums1` becomes **equal** to `nums2`. Two arrays are considered **equal** when they contain the same integers with the same frequencies.

Return the integer `x`.

**Example 1:**

**Input:** nums1 = \[2,6,4\], nums2 = \[9,7,5\]

**Output:** 3

**Explanation:**

The integer added to each element of `nums1` is 3.

**Example 2:**

**Input:** nums1 = \[10\], nums2 = \[5\]

**Output:** -5

**Explanation:**

The integer added to each element of `nums1` is -5.

**Example 3:**

**Input:** nums1 = \[1,1,1,1\], nums2 = \[1,1,1,1\]

**Output:** 0

**Explanation:**

The integer added to each element of `nums1` is 0.

**Constraints:**

- `1 <= nums1.length == nums2.length <= 100`
- `0 <= nums1[i], nums2[i] <= 1000`
- The test cases are generated in a way that there is an integer `x` such that `nums1` can become equal to `nums2` by adding `x` to each element of `nums1`.

## Hints

- Notice that, after sorting both arrays, there should be a one-to-one correspondence between every element.
- Thus `x = min(nums2) - min(nums1)`.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def addedInteger(self, nums1: List[int], nums2: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int addedInteger(vector<int>& nums1, vector<int>& nums2) {
        
    }
};
```
