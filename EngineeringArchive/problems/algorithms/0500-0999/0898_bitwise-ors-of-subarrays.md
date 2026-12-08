---
id: "898"
slug: "bitwise-ors-of-subarrays"
difficulty: "Medium"
category: "Algorithms"
tags: ["bit-manipulation","array","dynamic-programming"]
ac_rate: 44.92763424861355
likes: 174
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/bitwise-ors-of-subarrays/"
leetcode_com_url: "https://leetcode.com/problems/bitwise-ors-of-subarrays/"
---

# 898. 子数组按位或操作 / Bitwise ORs of Subarrays

## 中文题目

给定一个整数数组 `arr`，返回所有 `arr` 的非空子数组的不同按位或的数量。

子数组的按位或是子数组中每个整数的按位或。含有一个整数的子数组的按位或就是该整数。

**子数组** 是数组内连续的非空元素序列。

**示例 1：**

```
输入：arr = [0]
输出：1
解释：
只有一个可能的结果 0 。
```

**示例 2：**

```
输入：arr = [1,1,2]
输出：3
解释：
可能的子数组为 [1]，[1]，[2]，[1, 1]，[1, 2]，[1, 1, 2]。
产生的结果为 1，1，2，1，3，3 。
有三个唯一值，所以答案是 3 。
```

**示例 3：**

```
输入：arr = [1,2,4]
输出：6
解释：
可能的结果是 1，2，3，4，6，以及 7 。
```

**提示：**

- `1 <= nums.length <= 5 * 104`
- `0 <= nums[i] <= 109`

## English Statement

Given an integer array `arr`, return *the number of distinct bitwise ORs of all the non-empty subarrays of* `arr`.

The bitwise OR of a subarray is the bitwise OR of each integer in the subarray. The bitwise OR of a subarray of one integer is that integer.

A **subarray** is a contiguous non-empty sequence of elements within an array.

**Example 1:**

```
Input: arr = [0]
Output: 1
Explanation: There is only one possible result: 0.
```

**Example 2:**

```
Input: arr = [1,1,2]
Output: 3
Explanation: The possible subarrays are [1], [1], [2], [1, 1], [1, 2], [1, 1, 2].
These yield the results 1, 1, 2, 1, 3, 3.
There are 3 unique values, so the answer is 3.
```

**Example 3:**

```
Input: arr = [1,2,4]
Output: 6
Explanation: The possible results are 1, 2, 3, 4, 6, and 7.
```

**Constraints:**

- `1 <= arr.length <= 5 * 104`
- `0 <= arr[i] <= 109`

## Hints

- Consider the the subarrays that end at index `i`. The number of unique bitwise OR for these subarrays is limited.

## Similar Questions

- [最长优雅子数组](https://leetcode.cn/problems/longest-nice-subarray/) (Medium)
- [按位或最大的最小子数组长度](https://leetcode.cn/problems/smallest-subarrays-with-maximum-bitwise-or/) (Medium)
- [所有子序列和的按位或](https://leetcode.cn/problems/bitwise-or-of-all-subsequence-sums/) (Medium)
- [求出数组中最大序列值](https://leetcode.cn/problems/find-the-maximum-sequence-value-of-array/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def subarrayBitwiseORs(self, arr: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int subarrayBitwiseORs(vector<int>& arr) {
        
    }
};
```
