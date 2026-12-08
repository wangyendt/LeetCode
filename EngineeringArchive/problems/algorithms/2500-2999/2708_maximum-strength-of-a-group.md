---
id: "2708"
slug: "maximum-strength-of-a-group"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","bit-manipulation","array","dynamic-programming","backtracking","enumeration","sorting"]
ac_rate: 33.57279536384014
likes: 82
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/maximum-strength-of-a-group/"
leetcode_com_url: "https://leetcode.com/problems/maximum-strength-of-a-group/"
---

# 2708. 一个小组的最大实力值 / Maximum Strength of a Group

## 中文题目

给你一个下标从 **0** 开始的整数数组 `nums` ，它表示一个班级中所有学生在一次考试中的成绩。老师想选出一部分同学组成一个 **非空** 小组，且这个小组的 **实力值** 最大，如果这个小组里的学生下标为 `i0`, `i1`, `i2`, ... , `ik` ，那么这个小组的实力值定义为 `nums[i0] * nums[i1] * nums[i2] * ... * nums[ik​]` 。

请你返回老师创建的小组能得到的最大实力值为多少。

**示例 1：**

```
输入：nums = [3,-1,-5,2,5,-9]
输出：1350
解释：一种构成最大实力值小组的方案是选择下标为 [0,2,3,4,5] 的学生。实力值为 3 * (-5) * 2 * 5 * (-9) = 1350 ，这是可以得到的最大实力值。
```

**示例 2：**

```
输入：nums = [-4,-5,-4]
输出：20
解释：选择下标为 [0, 1] 的学生。得到的实力值为 20 。我们没法得到更大的实力值。
```

**提示：**

- `1 <= nums.length <= 13`
- `-9 <= nums[i] <= 9`

## English Statement

You are given a **0-indexed** integer array `nums` representing the score of students in an exam. The teacher would like to form one **non-empty** group of students with maximal **strength**, where the strength of a group of students of indices `i0`, `i1`, `i2`, ... , `ik` is defined as `nums[i0] * nums[i1] * nums[i2] * ... * nums[ik​]`.

Return *the maximum strength of a group the teacher can create*.

**Example 1:**

```
Input: nums = [3,-1,-5,2,5,-9]
Output: 1350
Explanation: One way to form a group of maximal strength is to group the students at indices [0,2,3,4,5]. Their strength is 3 * (-5) * 2 * 5 * (-9) = 1350, which we can show is optimal.
```

**Example 2:**

```
Input: nums = [-4,-5,-4]
Output: 20
Explanation: Group the students at indices [0, 1] . Then, we’ll have a resulting strength of 20. We cannot achieve greater strength.
```

**Constraints:**

- `1 <= nums.length <= 13`
- `-9 <= nums[i] <= 9`

## Hints

- Try to generate all pairs of subsets and check which group provides maximal strength.
- It can also be solved in O(NlogN) by sorting the array and using all positive integers.
- Use negative integers only in pairs such that their product becomes positive.

## Similar Questions

- [K 个不相交子数组的最大能量值](https://leetcode.cn/problems/maximum-strength-of-k-disjoint-subarrays/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def maxStrength(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long maxStrength(vector<int>& nums) {
        
    }
};
```
