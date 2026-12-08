---
id: "2860"
slug: "happy-students"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","enumeration","sorting"]
ac_rate: 67.58118701007838
likes: 74
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/happy-students/"
leetcode_com_url: "https://leetcode.com/problems/happy-students/"
---

# 2860. 让所有学生保持开心的分组方法数 / Happy Students

## 中文题目

给你一个下标从 **0** 开始、长度为 `n` 的整数数组 `nums` ，其中 `n` 是班级中学生的总数。班主任希望能够在让所有学生保持开心的情况下选出一组学生：

如果能够满足下述两个条件之一，则认为第 `i` 位学生将会保持开心：

- 这位学生被选中，并且被选中的学生人数 **严格大于** `nums[i]` 。
- 这位学生没有被选中，并且被选中的学生人数 **严格小于** `nums[i]` 。

返回能够满足让所有学生保持开心的分组方法的数目。

**示例 1：**

```
输入：nums = [1,1]
输出：2
解释：
有两种可行的方法：
班主任没有选中学生。
班主任选中所有学生形成一组。 
如果班主任仅选中一个学生来完成分组，那么两个学生都无法保持开心。因此，仅存在两种可行的方法。
```

**示例 2：**

```
输入：nums = [6,0,3,3,6,7,2,7]
输出：3
解释：
存在三种可行的方法：
班主任选中下标为 1 的学生形成一组。
班主任选中下标为 1、2、3、6 的学生形成一组。
班主任选中所有学生形成一组。 
```

**提示：**

- `1 <= nums.length <= 105`
- `0 <= nums[i] < nums.length`

## English Statement

You are given a **0-indexed** integer array `nums` of length `n` where `n` is the total number of students in the class. The class teacher tries to select a group of students so that all the students remain happy.

The `ith` student will become happy if one of these two conditions is met:

- The student is selected and the total number of selected students is **strictly greater than** `nums[i]`.
- The student is not selected and the total number of selected students is **strictly** **less than** `nums[i]`.

Return *the number of ways to select a group of students so that everyone remains happy.*

**Example 1:**

```
Input: nums = [1,1]
Output: 2
Explanation: 
The two possible ways are:
The class teacher selects no student.
The class teacher selects both students to form the group. 
If the class teacher selects just one student to form a group then the both students will not be happy. Therefore, there are only two possible ways.
```

**Example 2:**

```
Input: nums = [6,0,3,3,6,7,2,7]
Output: 3
Explanation: 
The three possible ways are:
The class teacher selects the student with index = 1 to form the group.
The class teacher selects the students with index = 1, 2, 3, 6 to form the group.
The class teacher selects all the students to form the group.
```

**Constraints:**

- `1 <= nums.length <= 105`
- `0 <= nums[i] < nums.length`

## Hints

- If a student with `nums[i] = x` is selected, all the students with `nums[j] <= x` must be selected.
- If a student with `nums[i] = x` is not selected, all the students with `nums[j] >= x` must not be selected.
- Sort values in `nums` and try all possible values for `x` from `0` to `n` separately.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def countWays(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int countWays(vector<int>& nums) {
        
    }
};
```
