---
id: "3289"
slug: "the-two-sneaky-numbers-of-digitville"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","hash-table","math"]
ac_rate: 86.4367417677643
likes: 27
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/the-two-sneaky-numbers-of-digitville/"
leetcode_com_url: "https://leetcode.com/problems/the-two-sneaky-numbers-of-digitville/"
---

# 3289. 数字小镇中的捣蛋鬼 / The Two Sneaky Numbers of Digitville

## 中文题目

数字小镇 Digitville 中，存在一个数字列表 `nums`，其中包含从 `0` 到 `n - 1` 的整数。每个数字本应 **只出现一次**，然而，有 **两个** 顽皮的数字额外多出现了一次，使得列表变得比正常情况下更长。

为了恢复 Digitville 的和平，作为小镇中的名侦探，请你找出这两个顽皮的数字。

返回一个长度为 2 的数组，包含这两个数字（顺序任意）。

**示例 1：**

**输入：** nums = \[0,1,1,0\]

**输出：** \[0,1\]

**解释：**

数字 0 和 1 分别在数组中出现了两次。

**示例 2：**

**输入：** nums = \[0,3,2,1,3,2\]

**输出：** \[2,3\]

**解释:**

数字 2 和 3 分别在数组中出现了两次。

**示例 3：**

**输入：** nums = \[7,1,5,4,3,4,6,0,9,5,8,2\]

**输出：** \[4,5\]

**解释:**

数字 4 和 5 分别在数组中出现了两次。

**提示：**

- `2 <= n <= 100`
- `nums.length == n + 2`
- `0 <= nums[i] < n`
- 输入保证 `nums` 中 **恰好** 包含两个重复的元素。

## English Statement

In the town of Digitville, there was a list of numbers called `nums` containing integers from `0` to `n - 1`. Each number was supposed to appear **exactly once** in the list, however, **two** mischievous numbers sneaked in an *additional time*, making the list longer than usual.

As the town detective, your task is to find these two sneaky numbers. Return an array of size **two** containing the two numbers (in *any order*), so peace can return to Digitville.

**Example 1:**

**Input:** nums = \[0,1,1,0\]

**Output:** \[0,1\]

**Explanation:**

The numbers 0 and 1 each appear twice in the array.

**Example 2:**

**Input:** nums = \[0,3,2,1,3,2\]

**Output:** \[2,3\]

**Explanation:**

The numbers 2 and 3 each appear twice in the array.

**Example 3:**

**Input:** nums = \[7,1,5,4,3,4,6,0,9,5,8,2\]

**Output:** \[4,5\]

**Explanation:**

The numbers 4 and 5 each appear twice in the array.

**Constraints:**

- `2 <= n <= 100`
- `nums.length == n + 2`
- `0 <= nums[i] < n`
- The input is generated such that `nums` contains **exactly** two repeated elements.

## Hints

- To solve the problem without the extra space, we need to think about how many times each number occurs in relation to the index.

## Similar Questions

- [数组中重复的数据](https://leetcode.cn/problems/find-all-duplicates-in-an-array/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def getSneakyNumbers(self, nums: List[int]) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> getSneakyNumbers(vector<int>& nums) {
        
    }
};
```
