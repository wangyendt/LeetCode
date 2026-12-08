---
id: "2790"
slug: "maximum-number-of-groups-with-increasing-length"
difficulty: "Hard"
category: "Algorithms"
tags: ["greedy","array","math","binary-search","sorting"]
ac_rate: 25.028916591697726
likes: 43
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximum-number-of-groups-with-increasing-length/"
leetcode_com_url: "https://leetcode.com/problems/maximum-number-of-groups-with-increasing-length/"
---

# 2790. 长度递增组的最大数目 / Maximum Number of Groups With Increasing Length

## 中文题目

给你一个下标从 **0** 开始、长度为 `n` 的数组 `usageLimits` 。

你的任务是使用从 `0` 到 `n - 1` 的数字创建若干组，并确保每个数字 `i` 在 **所有组** 中使用的次数总共不超过 `usageLimits[i]` 次。此外，还必须满足以下条件：

- 每个组必须由 **不同** 的数字组成，也就是说，单个组内不能存在重复的数字。
- 每个组（除了第一个）的长度必须 **严格大于** 前一个组。

在满足所有条件的情况下，以整数形式返回可以创建的最大组数。

**示例 1：**

```
输入：usageLimits = [1,2,5]
输出：3
解释：在这个示例中，我们可以使用 0 至多一次，使用 1 至多 2 次，使用 2 至多 5 次。
一种既能满足所有条件，又能创建最多组的方式是： 
组 1 包含数字 [2] 。
组 2 包含数字 [1,2] 。
组 3 包含数字 [0,1,2] 。 
可以证明能够创建的最大组数是 3 。 
所以，输出是 3 。 
```

**示例 2：**

```
输入：usageLimits = [2,1,2]
输出：2
解释：在这个示例中，我们可以使用 0 至多 2 次，使用 1 至多 1 次，使用 2 至多 2 次。
一种既能满足所有条件，又能创建最多组的方式是： 
组 1 包含数字 [0] 。 
组 2 包含数字 [1,2] 。
可以证明能够创建的最大组数是 2 。 
所以，输出是 2 。 
```

**示例 3：**

```
输入：usageLimits = [1,1]
输出：1
解释：在这个示例中，我们可以使用 0 和 1 至多 1 次。 
一种既能满足所有条件，又能创建最多组的方式是：
组 1 包含数字 [0] 。
可以证明能够创建的最大组数是 1 。 
所以，输出是 1 。 
```

**提示：**

- `1 <= usageLimits.length <= 105`
- `1 <= usageLimits[i] <= 109`

## English Statement

You are given a **0-indexed** array `usageLimits` of length `n`.

Your task is to create **groups** using numbers from `0` to `n - 1`, ensuring that each number, `i`, is used no more than `usageLimits[i]` times in total **across all groups**. You must also satisfy the following conditions:

- Each group must consist of **distinct** numbers, meaning that no duplicate numbers are allowed within a single group.
- Each group (except the first one) must have a length **strictly greater** than the previous group.

Return *an integer denoting the **maximum** number of groups you can create while satisfying these conditions.*

**Example 1:**

```
Input: usageLimits = [1,2,5]
Output: 3
Explanation: In this example, we can use 0 at most once, 1 at most twice, and 2 at most five times.
One way of creating the maximum number of groups while satisfying the conditions is: 
Group 1 contains the number [2].
Group 2 contains the numbers [1,2].
Group 3 contains the numbers [0,1,2]. 
It can be shown that the maximum number of groups is 3. 
So, the output is 3. 
```

**Example 2:**

```
Input: usageLimits = [2,1,2]
Output: 2
Explanation: In this example, we can use 0 at most twice, 1 at most once, and 2 at most twice.
One way of creating the maximum number of groups while satisfying the conditions is:
Group 1 contains the number [0].
Group 2 contains the numbers [1,2].
It can be shown that the maximum number of groups is 2.
So, the output is 2. 
```

**Example 3:**

```
Input: usageLimits = [1,1]
Output: 1
Explanation: In this example, we can use both 0 and 1 at most once.
One way of creating the maximum number of groups while satisfying the conditions is:
Group 1 contains the number [0].
It can be shown that the maximum number of groups is 1.
So, the output is 1. 
```

**Constraints:**

- `1 <= usageLimits.length <= 105`
- `1 <= usageLimits[i] <= 109`

## Hints

- Can we solve this problem using sorting and binary search?
- Sort the array in increasing order and run a binary search on the number of groups, x.
- To determine if a value x is feasible, greedily distribute the numbers such that each group receives 1, 2, 3, ..., x numbers.

## Similar Questions

- [用户分组](https://leetcode.cn/problems/group-the-people-given-the-group-size-they-belong-to/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def maxIncreasingGroups(self, usageLimits: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maxIncreasingGroups(vector<int>& usageLimits) {
        
    }
};
```
