---
id: "217"
slug: "contains-duplicate"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","hash-table","sorting"]
ac_rate: 56.21708262575123
likes: 1185
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/contains-duplicate/"
leetcode_com_url: "https://leetcode.com/problems/contains-duplicate/"
---

# 217. 存在重复元素 / Contains Duplicate

## 中文题目

给你一个整数数组 `nums` 。如果任一值在数组中出现 **至少两次** ，返回 `true` ；如果数组中每个元素互不相同，返回 `false` 。

**示例 1：**

**输入：**nums = \[1,2,3,1\]

**输出：**true

**解释：**

元素 1 在下标 0 和 3 出现。

**示例 2：**

**输入：**nums = \[1,2,3,4\]

**输出：**false

**解释：**

所有元素都不同。

**示例 3：**

**输入：**nums = \[1,1,1,3,3,4,3,2,4,2\]

**输出：**true

**提示：**

- `1 <= nums.length <= 105`
- `-109 <= nums[i] <= 109`

## English Statement

Given an integer array `nums`, return `true` if any value appears **at least twice** in the array, and return `false` if every element is distinct.

**Example 1:**

**Input:** nums = \[1,2,3,1\]

**Output:** true

**Explanation:**

The element 1 occurs at the indices 0 and 3.

**Example 2:**

**Input:** nums = \[1,2,3,4\]

**Output:** false

**Explanation:**

All elements are distinct.

**Example 3:**

**Input:** nums = \[1,1,1,3,3,4,3,2,4,2\]

**Output:** true

**Constraints:**

- `1 <= nums.length <= 105`
- `-109 <= nums[i] <= 109`

## Hints

_No hints available._

## Similar Questions

- [存在重复元素 II](https://leetcode.cn/problems/contains-duplicate-ii/) (Easy)
- [存在重复元素 III](https://leetcode.cn/problems/contains-duplicate-iii/) (Hard)
- [使数组中所有元素都等于零](https://leetcode.cn/problems/make-array-zero-by-subtracting-equal-amounts/) (Easy)
- [找到字符串中合法的相邻数字](https://leetcode.cn/problems/find-valid-pair-of-adjacent-digits-in-string/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool containsDuplicate(vector<int>& nums) {
        
    }
};
```
