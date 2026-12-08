---
id: "2597"
slug: "the-number-of-beautiful-subsets"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","hash-table","math","dynamic-programming","backtracking","combinatorics","sorting"]
ac_rate: 50.478459157911885
likes: 97
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/the-number-of-beautiful-subsets/"
leetcode_com_url: "https://leetcode.com/problems/the-number-of-beautiful-subsets/"
---

# 2597. 美丽子集的数目 / The Number of Beautiful Subsets

## 中文题目

给你一个由正整数组成的数组 `nums` 和一个 **正** 整数 `k` 。

如果 `nums` 的子集中，任意两个整数的绝对差均不等于 `k` ，则认为该子数组是一个 **美丽** 子集。

返回数组 `nums` 中 **非空** 且 **美丽** 的子集数目。

`nums` 的子集定义为：可以经由 `nums` 删除某些元素（也可能不删除）得到的一个数组。只有在删除元素时选择的索引不同的情况下，两个子集才会被视作是不同的子集。

**示例 1：**

```
输入：nums = [2,4,6], k = 2
输出：4
解释：数组 nums 中的美丽子集有：[2], [4], [6], [2, 6] 。
可以证明数组 [2,4,6] 中只存在 4 个美丽子集。
```

**示例 2：**

```
输入：nums = [1], k = 1
输出：1
解释：数组 nums 中的美丽数组有：[1] 。
可以证明数组 [1] 中只存在 1 个美丽子集。 
```

**提示：**

- `1 <= nums.length <= 18`
- `1 <= nums[i], k <= 1000`

## English Statement

You are given an array `nums` of positive integers and a **positive** integer `k`.

A subset of `nums` is **beautiful** if it does not contain two integers with an absolute difference equal to `k`.

Return *the number of **non-empty beautiful** subsets of the array* `nums`.

A **subset** of `nums` is an array that can be obtained by deleting some (possibly none) elements from `nums`. Two subsets are different if and only if the chosen indices to delete are different.

**Example 1:**

```
Input: nums = [2,4,6], k = 2
Output: 4
Explanation: The beautiful subsets of the array nums are: [2], [4], [6], [2, 6].
It can be proved that there are only 4 beautiful subsets in the array [2,4,6].
```

**Example 2:**

```
Input: nums = [1], k = 1
Output: 1
Explanation: The beautiful subset of the array nums is [1].
It can be proved that there is only 1 beautiful subset in the array [1].
```

**Constraints:**

- `1 <= nums.length <= 18`
- `1 <= nums[i], k <= 1000`

## Hints

- Sort the array nums and create another array cnt of size nums\[i\].
- Use backtracking to generate all the beautiful subsets. If cnt\[nums\[i\] - k\] is positive, then it is impossible to add nums\[i\] in the subset, and we just move to the next index. Otherwise, it is also possible to add nums\[i\] in the subset, in this case, increase cnt\[nums\[i\]\], and move to the next index.
- Bonus: Can you solve the problem in O(n log n)?

## Similar Questions

- [构建字典序最大的可行序列](https://leetcode.cn/problems/construct-the-lexicographically-largest-valid-sequence/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def beautifulSubsets(self, nums: List[int], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int beautifulSubsets(vector<int>& nums, int k) {
        
    }
};
```
