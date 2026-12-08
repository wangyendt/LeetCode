---
id: "718"
slug: "maximum-length-of-repeated-subarray"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","binary-search","dynamic-programming","sliding-window","hash-function","rolling-hash"]
ac_rate: 57.03307457906092
likes: 1265
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximum-length-of-repeated-subarray/"
leetcode_com_url: "https://leetcode.com/problems/maximum-length-of-repeated-subarray/"
---

# 718. 最长重复子数组 / Maximum Length of Repeated Subarray

## 中文题目

给两个整数数组 `nums1` 和 `nums2` ，返回 *两个数组中 **公共的** 、长度最长的子数组的长度* 。

**示例 1：**

```
输入：nums1 = [1,2,3,2,1], nums2 = [3,2,1,4,7]
输出：3
解释：长度最长的公共子数组是 [3,2,1] 。
```

**示例 2：**

```
输入：nums1 = [0,0,0,0,0], nums2 = [0,0,0,0,0]
输出：5
```

**提示：**

- `1 <= nums1.length, nums2.length <= 1000`
- `0 <= nums1[i], nums2[i] <= 100`

## English Statement

Given two integer arrays `nums1` and `nums2`, return *the maximum length of a subarray that appears in **both** arrays*.

**Example 1:**

```
Input: nums1 = [1,2,3,2,1], nums2 = [3,2,1,4,7]
Output: 3
Explanation: The repeated subarray with maximum length is [3,2,1].
```

**Example 2:**

```
Input: nums1 = [0,0,0,0,0], nums2 = [0,0,0,0,0]
Output: 5
Explanation: The repeated subarray with maximum length is [0,0,0,0,0].
```

**Constraints:**

- `1 <= nums1.length, nums2.length <= 1000`
- `0 <= nums1[i], nums2[i] <= 100`

## Hints

- Use dynamic programming. dp\[i\]\[j\] will be the longest common prefix of A\[i:\] and B\[j:\].
- The answer is max(dp\[i\]\[j\]) over all i, j.

## Similar Questions

- [长度最小的子数组](https://leetcode.cn/problems/minimum-size-subarray-sum/) (Medium)
- [最长公共子路径](https://leetcode.cn/problems/longest-common-subpath/) (Hard)
- [求出最长好子序列 II](https://leetcode.cn/problems/find-the-maximum-length-of-a-good-subsequence-ii/) (Hard)
- [求出最长好子序列 I](https://leetcode.cn/problems/find-the-maximum-length-of-a-good-subsequence-i/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def findLength(self, nums1: list[int], nums2: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int findLength(vector<int>& nums1, vector<int>& nums2) {
        
    }
};
```
