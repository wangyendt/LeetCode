---
id: "1477"
slug: "find-two-non-overlapping-sub-arrays-each-with-target-sum"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","hash-table","binary-search","dynamic-programming","sliding-window"]
ac_rate: 41.201280082872415
likes: 203
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/find-two-non-overlapping-sub-arrays-each-with-target-sum/"
leetcode_com_url: "https://leetcode.com/problems/find-two-non-overlapping-sub-arrays-each-with-target-sum/"
---

# 1477. 找两个和为目标值且不重叠的子数组 / Find Two Non-overlapping Sub-arrays Each With Target Sum

## 中文题目

给你一个整数数组 `arr` 和一个整数值 `target` 。

请你在 `arr` 中找 **两个互不重叠的子数组** 且它们的和都等于 `target` 。可能会有多种方案，请你返回满足要求的两个子数组长度和的 **最小值** 。

请返回满足要求的 **最小** 长度和，如果无法找到这样的两个子数组，请返回 `-1`。

**示例 1：**

```
输入：arr = [3,2,2,4,3], target = 3
输出：2
解释：只有两个子数组和为 3 （[3] 和 [3]）。它们的长度和为 2 。
```

**示例 2：**

```
输入：arr = [7,3,4,7], target = 7
输出：2
解释：尽管我们有 3 个互不重叠的子数组和为 7 （[7], [3,4] 和 [7]），但我们会选择第一个和第三个子数组，因为它们的长度和 2 是最小值。
```

**示例 3：**

```
输入：arr = [4,3,2,6,2,3,4], target = 6
输出：-1
解释：我们只有一个和为 6 的子数组。
```

**提示：**

- `1 <= arr.length <= 10^5`
- `1 <= arr[i] <= 1000`
- `1 <= target <= 10^8`

## English Statement

You are given an array of integers `arr` and an integer `target`.

You have to find **two non-overlapping sub-arrays** of `arr` each with a sum equal `target`. There can be multiple answers so you have to find an answer where the sum of the lengths of the two sub-arrays is **minimum**.

Return the **minimum** sum of the lengths of the two required sub-arrays, or return `-1` if you cannot find such two sub-arrays.

**Example 1:**

```
Input: arr = [3,2,2,4,3], target = 3
Output: 2
Explanation: Only two sub-arrays have sum = 3 ([3] and [3]). The sum of their lengths is 2.
```

**Example 2:**

```
Input: arr = [7,3,4,7], target = 7
Output: 2
Explanation: Although we have three non-overlapping sub-arrays of sum = 7 ([7], [3,4] and [7]), but we will choose the first and third sub-arrays as the sum of their lengths is 2.
```

**Example 3:**

```
Input: arr = [4,3,2,6,2,3,4], target = 6
Output: -1
Explanation: We have only one sub-array of sum = 6.
```

**Constraints:**

- `1 <= arr.length <= 105`
- `1 <= arr[i] <= 1000`
- `1 <= target <= 108`

## Hints

- Let's create two arrays prefix and suffix where prefix\[i\] is the minimum length of sub-array ends before i and has sum = k, suffix\[i\] is the minimum length of sub-array starting at or after i and has sum = k.
- The answer we are searching for is min(prefix\[i\] + suffix\[i\]) for all values of i from 0 to n-1 where n == arr.length.
- If you are still stuck with how to build prefix and suffix, you can store for each index i the length of the sub-array starts at i and has sum = k or infinity otherwise, and you can use it to build both prefix and suffix.

## Similar Questions

- [和相等的子数组](https://leetcode.cn/problems/find-subarrays-with-equal-sum/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def minSumOfLengths(self, arr: list[int], target: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minSumOfLengths(vector<int>& arr, int target) {
        
    }
};
```
