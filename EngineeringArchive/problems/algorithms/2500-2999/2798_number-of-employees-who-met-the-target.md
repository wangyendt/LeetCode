---
id: "2798"
slug: "number-of-employees-who-met-the-target"
difficulty: "Easy"
category: "Algorithms"
tags: ["array"]
ac_rate: 88.01023938010239
likes: 38
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/number-of-employees-who-met-the-target/"
leetcode_com_url: "https://leetcode.com/problems/number-of-employees-who-met-the-target/"
---

# 2798. 满足目标工作时长的员工数目 / Number of Employees Who Met the Target

## 中文题目

公司里共有 `n` 名员工，按从 `0` 到 `n - 1` 编号。每个员工 `i` 已经在公司工作了 `hours[i]` 小时。

公司要求每位员工工作 **至少** `target` 小时。

给你一个下标从 **0** 开始、长度为 `n` 的非负整数数组 `hours` 和一个非负整数 `target` 。

请你用整数表示并返回工作至少 `target` 小时的员工数。

**示例 1：**

```
输入：hours = [0,1,2,3,4], target = 2
输出：3
解释：公司要求每位员工工作至少 2 小时。
- 员工 0 工作 0 小时，不满足要求。
- 员工 1 工作 1 小时，不满足要求。
- 员工 2 工作 2 小时，满足要求。
- 员工 3 工作 3 小时，满足要求。
- 员工 4 工作 4 小时，满足要求。
共有 3 位满足要求的员工。
```

**示例 2：**

```
输入：hours = [5,1,4,2,2], target = 6
输出：0
解释：公司要求每位员工工作至少 6 小时。
共有 0 位满足要求的员工。
```

**提示：**

- `1 <= n == hours.length <= 50`
- `0 <= hours[i], target <= 105`

## English Statement

There are `n` employees in a company, numbered from `0` to `n - 1`. Each employee `i` has worked for `hours[i]` hours in the company.

The company requires each employee to work for **at least** `target` hours.

You are given a **0-indexed** array of non-negative integers `hours` of length `n` and a non-negative integer `target`.

Return *the integer denoting the number of employees who worked at least* `target` *hours*.

**Example 1:**

```
Input: hours = [0,1,2,3,4], target = 2
Output: 3
Explanation: The company wants each employee to work for at least 2 hours.
- Employee 0 worked for 0 hours and didn't meet the target.
- Employee 1 worked for 1 hours and didn't meet the target.
- Employee 2 worked for 2 hours and met the target.
- Employee 3 worked for 3 hours and met the target.
- Employee 4 worked for 4 hours and met the target.
There are 3 employees who met the target.
```

**Example 2:**

```
Input: hours = [5,1,4,2,2], target = 6
Output: 0
Explanation: The company wants each employee to work for at least 6 hours.
There are 0 employees who met the target.
```

**Constraints:**

- `1 <= n == hours.length <= 50`
- `0 <= hours[i], target <= 105`

## Hints

- Iterate over the elements of array hours and check if the value is greater than or equal to target.

## Similar Questions

- [超过阈值的最少操作数 I](https://leetcode.cn/problems/minimum-operations-to-exceed-threshold-value-i/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def numberOfEmployeesWhoMetTarget(self, hours: List[int], target: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int numberOfEmployeesWhoMetTarget(vector<int>& hours, int target) {
        
    }
};
```
