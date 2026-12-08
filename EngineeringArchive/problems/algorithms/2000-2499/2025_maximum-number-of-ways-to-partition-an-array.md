---
id: "2025"
slug: "maximum-number-of-ways-to-partition-an-array"
difficulty: "Hard"
category: "Algorithms"
tags: ["array","hash-table","counting","enumeration","prefix-sum"]
ac_rate: 35.03058356753182
likes: 47
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/maximum-number-of-ways-to-partition-an-array/"
leetcode_com_url: "https://leetcode.com/problems/maximum-number-of-ways-to-partition-an-array/"
---

# 2025. 分割数组的最多方案数 / Maximum Number of Ways to Partition an Array

## 中文题目

给你一个下标从 **0** 开始且长度为 `n` 的整数数组 `nums` 。**分割** 数组 `nums` 的方案数定义为符合以下两个条件的 `pivot` 数目：

- `1 <= pivot < n`
- `nums[0] + nums[1] + ... + nums[pivot - 1] == nums[pivot] + nums[pivot + 1] + ... + nums[n - 1]`

同时给你一个整数 `k` 。你可以将 `nums` 中 **一个** 元素变为 `k` 或 **不改变** 数组。

请你返回在 **至多** 改变一个元素的前提下，**最多** 有多少种方法 **分割** `nums` 使得上述两个条件都满足。

**示例 1：**

```
输入：nums = [2,-1,2], k = 3
输出：1
解释：一个最优的方案是将 nums[0] 改为 k 。数组变为 [3,-1,2] 。
有一种方法分割数组：
- pivot = 2 ，我们有分割 [3,-1 | 2]：3 + -1 == 2 。
```

**示例 2：**

```
输入：nums = [0,0,0], k = 1
输出：2
解释：一个最优的方案是不改动数组。
有两种方法分割数组：
- pivot = 1 ，我们有分割 [0 | 0,0]：0 == 0 + 0 。
- pivot = 2 ，我们有分割 [0,0 | 0]: 0 + 0 == 0 。
```

**示例 3：**

```
输入：nums = [22,4,-25,-20,-15,15,-16,7,19,-10,0,-13,-14], k = -33
输出：4
解释：一个最优的方案是将 nums[2] 改为 k 。数组变为 [22,4,-33,-20,-15,15,-16,7,19,-10,0,-13,-14] 。
有四种方法分割数组。
```

**提示：**

- `n == nums.length`
- `2 <= n <= 105`
- `-105 <= k, nums[i] <= 105`

## English Statement

You are given a **0-indexed** integer array `nums` of length `n`. The number of ways to **partition** `nums` is the number of `pivot` indices that satisfy both conditions:

- `1 <= pivot < n`
- `nums[0] + nums[1] + ... + nums[pivot - 1] == nums[pivot] + nums[pivot + 1] + ... + nums[n - 1]`

You are also given an integer `k`. You can choose to change the value of **one** element of `nums` to `k`, or to leave the array **unchanged**.

Return *the **maximum** possible number of ways to **partition*** `nums` *to satisfy both conditions after changing **at most** one element*.

**Example 1:**

```
Input: nums = [2,-1,2], k = 3
Output: 1
Explanation: One optimal approach is to change nums[0] to k. The array becomes [3,-1,2].
There is one way to partition the array:
- For pivot = 2, we have the partition [3,-1 | 2]: 3 + -1 == 2.
```

**Example 2:**

```
Input: nums = [0,0,0], k = 1
Output: 2
Explanation: The optimal approach is to leave the array unchanged.
There are two ways to partition the array:
- For pivot = 1, we have the partition [0 | 0,0]: 0 == 0 + 0.
- For pivot = 2, we have the partition [0,0 | 0]: 0 + 0 == 0.
```

**Example 3:**

```
Input: nums = [22,4,-25,-20,-15,15,-16,7,19,-10,0,-13,-14], k = -33
Output: 4
Explanation: One optimal approach is to change nums[2] to k. The array becomes [22,4,-33,-20,-15,15,-16,7,19,-10,0,-13,-14].
There are four ways to partition the array.
```

**Constraints:**

- `n == nums.length`
- `2 <= n <= 105`
- `-105 <= k, nums[i] <= 105`

## Hints

- A pivot point splits the array into equal prefix and suffix. If no change is made to the array, the goal is to find the number of pivot p such that prefix\[p-1\] == suffix\[p\].
- Consider how prefix and suffix will change when we change a number nums\[i\] to k.
- When sweeping through each element, can you find the total number of pivots where the difference of prefix and suffix happens to equal to the changes of k-nums\[i\].

## Similar Questions

- [分割等和子集](https://leetcode.cn/problems/partition-equal-subset-sum/) (Medium)
- [划分为k个相等的子集](https://leetcode.cn/problems/partition-to-k-equal-sum-subsets/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def waysToPartition(self, nums: List[int], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int waysToPartition(vector<int>& nums, int k) {
        
    }
};
```
