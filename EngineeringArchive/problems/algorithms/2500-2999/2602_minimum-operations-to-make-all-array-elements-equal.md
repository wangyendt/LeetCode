---
id: "2602"
slug: "minimum-operations-to-make-all-array-elements-equal"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","binary-search","prefix-sum","sorting"]
ac_rate: 43.570177633224915
likes: 86
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/minimum-operations-to-make-all-array-elements-equal/"
leetcode_com_url: "https://leetcode.com/problems/minimum-operations-to-make-all-array-elements-equal/"
---

# 2602. 使数组元素全部相等的最少操作次数 / Minimum Operations to Make All Array Elements Equal

## 中文题目

给你一个正整数数组 `nums` 。

同时给你一个长度为 `m` 的整数数组 `queries` 。第 `i` 个查询中，你需要将 `nums` 中所有元素变成 `queries[i]` 。你可以执行以下操作 **任意** 次：

- 将数组里一个元素 **增大** 或者 **减小** `1` 。

请你返回一个长度为 `m` 的数组 `answer` ，其中 `answer[i]`是将 `nums` 中所有元素变成 `queries[i]` 的 **最少** 操作次数。

**注意**，每次查询后，数组变回最开始的值。

**示例 1：**

```
输入：nums = [3,1,6,8], queries = [1,5]
输出：[14,10]
解释：第一个查询，我们可以执行以下操作：
- 将 nums[0] 减小 2 次，nums = [1,1,6,8] 。
- 将 nums[2] 减小 5 次，nums = [1,1,1,8] 。
- 将 nums[3] 减小 7 次，nums = [1,1,1,1] 。
第一个查询的总操作次数为 2 + 5 + 7 = 14 。
第二个查询，我们可以执行以下操作：
- 将 nums[0] 增大 2 次，nums = [5,1,6,8] 。
- 将 nums[1] 增大 4 次，nums = [5,5,6,8] 。
- 将 nums[2] 减小 1 次，nums = [5,5,5,8] 。
- 将 nums[3] 减小 3 次，nums = [5,5,5,5] 。
第二个查询的总操作次数为 2 + 4 + 1 + 3 = 10 。
```

**示例 2：**

```
输入：nums = [2,9,6,3], queries = [10]
输出：[20]
解释：我们可以将数组中所有元素都增大到 10 ，总操作次数为 8 + 1 + 4 + 7 = 20 。
```

**提示：**

- `n == nums.length`
- `m == queries.length`
- `1 <= n, m <= 105`
- `1 <= nums[i], queries[i] <= 109`

## English Statement

You are given an array `nums` consisting of positive integers.

You are also given an integer array `queries` of size `m`. For the `ith` query, you want to make all of the elements of `nums` equal to`  queries[i] `. You can perform the following operation on the array **any** number of times:

- **Increase** or **decrease** an element of the array by `1`.

Return *an array* `answer` *of size* `m` *where* `answer[i]` *is the **minimum** number of operations to make all elements of* `nums` *equal to* `queries[i]`.

**Note** that after each query the array is reset to its original state.

**Example 1:**

```
Input: nums = [3,1,6,8], queries = [1,5]
Output: [14,10]
Explanation: For the first query we can do the following operations:
- Decrease nums[0] 2 times, so that nums = [1,1,6,8].
- Decrease nums[2] 5 times, so that nums = [1,1,1,8].
- Decrease nums[3] 7 times, so that nums = [1,1,1,1].
So the total number of operations for the first query is 2 + 5 + 7 = 14.
For the second query we can do the following operations:
- Increase nums[0] 2 times, so that nums = [5,1,6,8].
- Increase nums[1] 4 times, so that nums = [5,5,6,8].
- Decrease nums[2] 1 time, so that nums = [5,5,5,8].
- Decrease nums[3] 3 times, so that nums = [5,5,5,5].
So the total number of operations for the second query is 2 + 4 + 1 + 3 = 10.
```

**Example 2:**

```
Input: nums = [2,9,6,3], queries = [10]
Output: [20]
Explanation: We can increase each value in the array to 10. The total number of operations will be 8 + 1 + 4 + 7 = 20.
```

**Constraints:**

- `n == nums.length`
- `m == queries.length`
- `1 <= n, m <= 105`
- `1 <= nums[i], queries[i] <= 109`

## Hints

- For each query, you should decrease all elements greater than queries\[i\] and increase all elements less than queries\[i\].
- The answer is the sum of absolute differences between queries\[i\] and every element of the array. How do you calculate that optimally?

## Similar Questions

- [最小操作次数使数组元素相等 II](https://leetcode.cn/problems/minimum-moves-to-equal-array-elements-ii/) (Medium)
- [使数组相等的最小开销](https://leetcode.cn/problems/minimum-cost-to-make-array-equal/) (Hard)
- [等值距离和](https://leetcode.cn/problems/sum-of-distances/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def minOperations(self, nums: List[int], queries: List[int]) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<long long> minOperations(vector<int>& nums, vector<int>& queries) {
        
    }
};
```
