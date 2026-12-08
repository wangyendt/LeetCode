---
id: "1"
slug: "two-sum"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","hash-table"]
ac_rate: 55.290071377174215
likes: 21583
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/two-sum/"
leetcode_com_url: "https://leetcode.com/problems/two-sum/"
---

# 1. 两数之和 / Two Sum

## 中文题目

给定一个整数数组 `nums` 和一个整数目标值 `target`，请你在该数组中找出 **和为目标值** *`target`* 的那 **两个** 整数，并返回它们的数组下标。

你可以假设每种输入只会对应一个答案，并且你不能使用两次相同的元素。

你可以按任意顺序返回答案。

**示例 1：**

```
输入：nums = [2,7,11,15], target = 9
输出：[0,1]
解释：因为 nums[0] + nums[1] == 9 ，返回 [0, 1] 。
```

**示例 2：**

```
输入：nums = [3,2,4], target = 6
输出：[1,2]
```

**示例 3：**

```
输入：nums = [3,3], target = 6
输出：[0,1]
```

**提示：**

- `2 <= nums.length <= 104`
- `-109 <= nums[i] <= 109`
- `-109 <= target <= 109`
- **只会存在一个有效答案**

**进阶：**你可以想出一个时间复杂度小于 `O(n2)` 的算法吗？

## English Statement

You are given an array of integers `nums` and an integer `target`, return *indices of the two numbers such that they add up to `target`*.

You may assume that each input would have ***exactly* one solution**, and you may not use the *same* element twice.

You can return the answer in any order.

**Example 1:**

**Input:** `nums = [2,7,11,15], target = 9`

**Output:** `[0,1]`

**Explanation:**

The sum of `nums[0]` and `nums[1]` is `2 + 7 = 9`, which equals the target. Therefore, the indices `[0, 1]` are returned.

**Example 2:**

**Input:** `nums = [3,2,4], target = 6`

**Output:** `[1,2]`

**Explanation:**

The sum of `nums[1]` and `nums[2]` is `2 + 4 = 6`, which equals the target. Therefore, the indices `[1, 2]` are returned.

**Example 3:**

**Input:** `nums = [3,3], target = 6`

**Output:** `[0,1]`

**Explanation:**

The sum of `nums[0]` and `nums[1]` is `3 + 3 = 6`, which equals the target. Therefore, the indices `[0, 1]` are returned.

**Constraints:**

- `2 <= nums.length <= 104`
- `-109 <= nums[i] <= 109`
- `-109 <= target <= 109`
- **Only one valid answer exists.**

**Follow-up:** Can you come up with an algorithm that is less than `O(n2)` time complexity?

## Hints

- A really brute force way would be to search for all possible pairs of numbers but that would be too slow. Again, it's best to try out brute force solutions just for completeness. It is from these brute force solutions that you can come up with optimizations.
- So, if we fix one of the numbers, say `x`, we have to scan the entire array to find the next number `y` which is `value - x` where value is the input parameter. Can we change our array somehow so that this search becomes faster?
- The second train of thought is, without changing the array, can we use additional space somehow? Like maybe a hash map to speed up the search?

## Similar Questions

- [三数之和](https://leetcode.cn/problems/3sum/) (Medium)
- [四数之和](https://leetcode.cn/problems/4sum/) (Medium)
- [两数之和 II - 输入有序数组](https://leetcode.cn/problems/two-sum-ii-input-array-is-sorted/) (Medium)
- [两数之和 III - 数据结构设计](https://leetcode.cn/problems/two-sum-iii-data-structure-design/) (Easy)
- [和为 K 的子数组](https://leetcode.cn/problems/subarray-sum-equals-k/) (Medium)
- [两数之和 IV - 输入二叉搜索树](https://leetcode.cn/problems/two-sum-iv-input-is-a-bst/) (Easy)
- [小于 K 的两数之和](https://leetcode.cn/problems/two-sum-less-than-k/) (Easy)
- [K 和数对的最大数目](https://leetcode.cn/problems/max-number-of-k-sum-pairs/) (Medium)
- [大餐计数](https://leetcode.cn/problems/count-good-meals/) (Medium)
- [差的绝对值为 K 的数对数目](https://leetcode.cn/problems/count-number-of-pairs-with-absolute-difference-k/) (Easy)
- [连接后等于目标字符串的字符串对](https://leetcode.cn/problems/number-of-pairs-of-strings-with-concatenation-equal-to-target/) (Medium)
- [找出数组中的所有 K 近邻下标](https://leetcode.cn/problems/find-all-k-distant-indices-in-an-array/) (Easy)
- [第一个出现两次的字母](https://leetcode.cn/problems/first-letter-to-appear-twice/) (Easy)
- [优质数对的数目](https://leetcode.cn/problems/number-of-excellent-pairs/) (Hard)
- [等差三元组的数目](https://leetcode.cn/problems/number-of-arithmetic-triplets/) (Easy)
- [边积分最高的节点](https://leetcode.cn/problems/node-with-highest-edge-score/) (Medium)
- [检查相同字母间的距离](https://leetcode.cn/problems/check-distances-between-same-letters/) (Easy)
- [和相等的子数组](https://leetcode.cn/problems/find-subarrays-with-equal-sum/) (Easy)
- [与对应负数同时存在的最大正整数](https://leetcode.cn/problems/largest-positive-integer-that-exists-with-its-negative/) (Easy)
- [不同的平均值数目](https://leetcode.cn/problems/number-of-distinct-averages/) (Easy)
- [统计和小于目标的下标对数目](https://leetcode.cn/problems/count-pairs-whose-sum-is-less-than-target/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> twoSum(vector<int>& nums, int target) {
        
    }
};
```
