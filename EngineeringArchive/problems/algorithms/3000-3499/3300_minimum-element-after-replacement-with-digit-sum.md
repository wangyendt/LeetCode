---
id: "3300"
slug: "minimum-element-after-replacement-with-digit-sum"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","math"]
ac_rate: 87.91477083564533
likes: 19
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-element-after-replacement-with-digit-sum/"
leetcode_com_url: "https://leetcode.com/problems/minimum-element-after-replacement-with-digit-sum/"
---

# 3300. 替换为数位和以后的最小元素 / Minimum Element After Replacement With Digit Sum

## 中文题目

给你一个整数数组 `nums` 。

请你将 `nums` 中每一个元素都替换为它的各个数位之 **和** 。

请你返回替换所有元素以后 `nums` 中的 **最小** 元素。

**示例 1：**

**输入：**nums = \[10,12,13,14\]

**输出：**1

**解释：**

`nums` 替换后变为 `[1, 3, 4, 5]` ，最小元素为 1 。

**示例 2：**

**输入：**nums = \[1,2,3,4\]

**输出：**1

**解释：**

`nums` 替换后变为 `[1, 2, 3, 4]` ，最小元素为 1 。

**示例 3：**

**输入：**nums = \[999,19,199\]

**输出：**10

**解释：**

`nums` 替换后变为 `[27, 10, 19]` ，最小元素为 10 。

**提示：**

- `1 <= nums.length <= 100`
- `1 <= nums[i] <= 104`

## English Statement

You are given an integer array `nums`.

You replace each element in `nums` with the **sum** of its digits.

Return the **minimum** element in `nums` after all replacements.

**Example 1:**

**Input:** nums = \[10,12,13,14\]

**Output:** 1

**Explanation:**

`nums` becomes `[1, 3, 4, 5]` after all replacements, with minimum element 1.

**Example 2:**

**Input:** nums = \[1,2,3,4\]

**Output:** 1

**Explanation:**

`nums` becomes `[1, 2, 3, 4]` after all replacements, with minimum element 1.

**Example 3:**

**Input:** nums = \[999,19,199\]

**Output:** 10

**Explanation:**

`nums` becomes `[27, 10, 19]` after all replacements, with minimum element 10.

**Constraints:**

- `1 <= nums.length <= 100`
- `1 <= nums[i] <= 104`

## Hints

- Convert to string and calculate the sum for each element.

## Similar Questions

- [字符串转化后的各位数字之和](https://leetcode.cn/problems/sum-of-digits-of-string-after-convert/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def minElement(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minElement(vector<int>& nums) {
        
    }
};
```
