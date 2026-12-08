---
id: "219"
slug: "contains-duplicate-ii"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","hash-table","sliding-window"]
ac_rate: 51.447959651535996
likes: 888
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/contains-duplicate-ii/"
leetcode_com_url: "https://leetcode.com/problems/contains-duplicate-ii/"
---

# 219. 存在重复元素 II / Contains Duplicate II

## 中文题目

给你一个整数数组 `nums` 和一个整数 `k` ，判断数组中是否存在两个 **不同的索引** `i` 和 `j` ，满足 `nums[i] == nums[j]` 且 `abs(i - j) <= k` 。如果存在，返回 `true` ；否则，返回 `false` 。

**示例 1：**

```
输入：nums = [1,2,3,1], k = 3
输出：true
```

**示例 2：**

```
输入：nums = [1,0,1,1], k = 1
输出：true
```

**示例 3：**

```
输入：nums = [1,2,3,1,2,3], k = 2
输出：false
```

**提示：**

- `1 <= nums.length <= 105`
- `-109 <= nums[i] <= 109`
- `0 <= k <= 105`

## English Statement

Given an integer array `nums` and an integer `k`, return `true` *if there are two **distinct indices*** `i` *and* `j` *in the array such that* `nums[i] == nums[j]` *and* `abs(i - j) <= k`.

**Example 1:**

```
Input: nums = [1,2,3,1], k = 3
Output: true
```

**Example 2:**

```
Input: nums = [1,0,1,1], k = 1
Output: true
```

**Example 3:**

```
Input: nums = [1,2,3,1,2,3], k = 2
Output: false
```

**Constraints:**

- `1 <= nums.length <= 105`
- `-109 <= nums[i] <= 109`
- `0 <= k <= 105`

## Hints

_No hints available._

## Similar Questions

- [存在重复元素](https://leetcode.cn/problems/contains-duplicate/) (Easy)
- [存在重复元素 III](https://leetcode.cn/problems/contains-duplicate-iii/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def containsNearbyDuplicate(self, nums: list[int], k: int) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool containsNearbyDuplicate(vector<int>& nums, int k) {
        
    }
};
```
