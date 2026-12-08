---
id: "1537"
slug: "get-the-maximum-score"
difficulty: "Hard"
category: "Algorithms"
tags: ["greedy","array","two-pointers","dynamic-programming"]
ac_rate: 44.22300614612503
likes: 113
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/get-the-maximum-score/"
leetcode_com_url: "https://leetcode.com/problems/get-the-maximum-score/"
---

# 1537. 最大得分 / Get the Maximum Score

## 中文题目

你有两个 **有序** 且数组内元素互不相同的数组 `nums1` 和 `nums2` 。

一条 **合法路径** 定义如下：

- 选择数组 `nums1` 或者 `nums2` 开始遍历（从下标 0 处开始）。
- 从左到右遍历当前数组。
- 如果你遇到了 `nums1` 和 `nums2` 中都存在的值，那么你可以切换路径到另一个数组对应数字处继续遍历（但在合法路径中重复数字只会被统计一次）。

**得分** 定义为合法路径中不同数字的和。

请你返回 *所有可能 **合法路径** 中的最大得分。*由于答案可能很大，请你将它对 10^9 + 7 取余后返回。

**示例 1：**

**![](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2020/08/02/sample_1_1893.png)**

```
输入：nums1 = [2,4,5,8,10], nums2 = [4,6,8,9]
输出：30
解释：合法路径包括：
[2,4,5,8,10], [2,4,5,8,9], [2,4,6,8,9], [2,4,6,8,10],（从 nums1 开始遍历）
[4,6,8,9], [4,5,8,10], [4,5,8,9], [4,6,8,10]  （从 nums2 开始遍历）
最大得分为上图中的绿色路径 [2,4,6,8,10] 。
```

**示例 2：**

```
输入：nums1 = [1,3,5,7,9], nums2 = [3,5,100]
输出：109
解释：最大得分由路径 [1,3,5,100] 得到。
```

**示例 3：**

```
输入：nums1 = [1,2,3,4,5], nums2 = [6,7,8,9,10]
输出：40
解释：nums1 和 nums2 之间无相同数字。
最大得分由路径[6,7,8,9,10]得到。
```

**提示：**

- `1 <= nums1.length, nums2.length <= 105`
- `1 <= nums1[i], nums2[i] <= 107`
- `nums1` 和 `nums2` 都是严格递增的数组。

## English Statement

You are given two **sorted** arrays of distinct integers `nums1` and `nums2`.

A **valid path** is defined as follows:

- Choose array `nums1` or `nums2` to traverse (from index-0).
- Traverse the current array from left to right.
- If you are reading any value that is present in `nums1` and `nums2` you are allowed to change your path to the other array. (Only one repeated value is considered in the valid path).

The **score** is defined as the sum of unique values in a valid path.

Return *the maximum score you can obtain of all possible **valid paths***. Since the answer may be too large, return it modulo `109 + 7`.

**Example 1:**

![](https://assets.leetcode.com/uploads/2020/07/16/sample_1_1893.png)

```
Input: nums1 = [2,4,5,8,10], nums2 = [4,6,8,9]
Output: 30
Explanation: Valid paths:
[2,4,5,8,10], [2,4,5,8,9], [2,4,6,8,9], [2,4,6,8,10],  (starting from nums1)
[4,6,8,9], [4,5,8,10], [4,5,8,9], [4,6,8,10]    (starting from nums2)
The maximum is obtained with the path in green [2,4,6,8,10].
```

**Example 2:**

```
Input: nums1 = [1,3,5,7,9], nums2 = [3,5,100]
Output: 109
Explanation: Maximum sum is obtained with the path [1,3,5,100].
```

**Example 3:**

```
Input: nums1 = [1,2,3,4,5], nums2 = [6,7,8,9,10]
Output: 40
Explanation: There are no common elements between nums1 and nums2.
Maximum sum is obtained with the path [6,7,8,9,10].
```

**Constraints:**

- `1 <= nums1.length, nums2.length <= 105`
- `1 <= nums1[i], nums2[i] <= 107`
- `nums1` and `nums2` are strictly increasing.

## Hints

- Partition the array by common integers, and choose the path with larger sum with a DP technique.

## Similar Questions

- [节点序列的最大得分](https://leetcode.cn/problems/maximum-score-of-a-node-sequence/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def maxSum(self, nums1: list[int], nums2: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maxSum(vector<int>& nums1, vector<int>& nums2) {
        
    }
};
```
