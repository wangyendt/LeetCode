---
id: "2956"
slug: "find-common-elements-between-two-arrays"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","hash-table"]
ac_rate: 86.23799419253965
likes: 43
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-common-elements-between-two-arrays/"
leetcode_com_url: "https://leetcode.com/problems/find-common-elements-between-two-arrays/"
---

# 2956. 找到两个数组中的公共元素 / Find Common Elements Between Two Arrays

## 中文题目

给你两个下标从 **0** 开始的整数数组 `nums1` 和 `nums2` ，它们分别含有 `n` 和 `m` 个元素。请你计算以下两个数值：

- `answer1`：使得 `nums1[i]` 在 `nums2` 中出现的下标 `i` 的数量。
- `answer2`：使得 `nums2[i]` 在 `nums1` 中出现的下标 `i` 的数量。

返回 `[answer1, answer2]`。

**示例 1：**

**输入：**nums1 = \[2,3,2\], nums2 = \[1,2\]

**输出：**\[2,1\]

**解释：**

![](https://assets.leetcode.com/uploads/2024/05/26/3488_find_common_elements_between_two_arrays-t1.gif)

**示例 2：**

**输入：**nums1 = \[4,3,2,3,1\], nums2 = \[2,2,5,2,3,6\]

**输出：**\[3,4\]

**解释：**

`nums1` 中下标在 1，2，3 的元素在 `nums2` 中也存在。所以 `answer1` 为 3。

`nums2` 中下标在 0，1，3，4 的元素在 `nums1` 中也存在。所以 `answer2` 为 4。

**示例 3：**

**输入：**nums1 = \[3,4,2,3\], nums2 = \[1,5\]

**输出：**\[0,0\]

**解释：**

`nums1` 和 `nums2` 中没有相同的数字，所以答案是 \[0,0\]。

**提示：**

- `n == nums1.length`
- `m == nums2.length`
- `1 <= n, m <= 100`
- `1 <= nums1[i], nums2[i] <= 100`

## English Statement

You are given two integer arrays `nums1` and `nums2` of sizes `n` and `m`, respectively. Calculate the following values:

- `answer1` : the number of indices `i` such that `nums1[i]` exists in `nums2`.
- `answer2` : the number of indices `i` such that `nums2[i]` exists in `nums1`.

Return `[answer1,answer2]`.

**Example 1:**

**Input:** nums1 = \[2,3,2\], nums2 = \[1,2\]

**Output:** \[2,1\]

**Explanation:**

![](https://assets.leetcode.com/uploads/2024/05/26/3488_find_common_elements_between_two_arrays-t1.gif)

**Example 2:**

**Input:** nums1 = \[4,3,2,3,1\], nums2 = \[2,2,5,2,3,6\]

**Output:** \[3,4\]

**Explanation:**

The elements at indices 1, 2, and 3 in `nums1` exist in `nums2` as well. So `answer1` is 3.

The elements at indices 0, 1, 3, and 4 in `nums2` exist in `nums1`. So `answer2` is 4.

**Example 3:**

**Input:** nums1 = \[3,4,2,3\], nums2 = \[1,5\]

**Output:** \[0,0\]

**Explanation:**

No numbers are common between `nums1` and `nums2`, so answer is \[0,0\].

**Constraints:**

- `n == nums1.length`
- `m == nums2.length`
- `1 <= n, m <= 100`
- `1 <= nums1[i], nums2[i] <= 100`

## Hints

- Since the constraints are small, you can use brute force to solve the problem.
- For each element `i` in `nums1`, iterate over all elements of `nums2` to find if it occurs.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def findIntersectionValues(self, nums1: List[int], nums2: List[int]) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> findIntersectionValues(vector<int>& nums1, vector<int>& nums2) {
        
    }
};
```
