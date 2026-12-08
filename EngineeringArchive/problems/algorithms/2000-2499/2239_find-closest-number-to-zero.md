---
id: "2239"
slug: "find-closest-number-to-zero"
difficulty: "Easy"
category: "Algorithms"
tags: ["array"]
ac_rate: 59.41552355797904
likes: 40
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/find-closest-number-to-zero/"
leetcode_com_url: "https://leetcode.com/problems/find-closest-number-to-zero/"
---

# 2239. 找到最接近 0 的数字 / Find Closest Number to Zero

## 中文题目

给你一个长度为 `n` 的整数数组 `nums` ，请你返回 `nums` 中最 **接近** `0` 的数字。如果有多个答案，请你返回它们中的 **最大值** 。

**示例 1：**

```
输入：nums = [-4,-2,1,4,8]
输出：1
解释：
-4 到 0 的距离为 |-4| = 4 。
-2 到 0 的距离为 |-2| = 2 。
1 到 0 的距离为 |1| = 1 。
4 到 0 的距离为 |4| = 4 。
8 到 0 的距离为 |8| = 8 。
所以，数组中距离 0 最近的数字为 1 。
```

**示例 2：**

```
输入：nums = [2,-1,1]
输出：1
解释：1 和 -1 都是距离 0 最近的数字，所以返回较大值 1 。
```

**提示：**

- `1 <= n <= 1000`
- `-105 <= nums[i] <= 105`

## English Statement

Given an integer array `nums` of size `n`, return *the number with the value **closest** to* `0` *in* `nums`. If there are multiple answers, return *the number with the **largest** value*.

**Example 1:**

```
Input: nums = [-4,-2,1,4,8]
Output: 1
Explanation:
The distance from -4 to 0 is |-4| = 4.
The distance from -2 to 0 is |-2| = 2.
The distance from 1 to 0 is |1| = 1.
The distance from 4 to 0 is |4| = 4.
The distance from 8 to 0 is |8| = 8.
Thus, the closest number to 0 in the array is 1.
```

**Example 2:**

```
Input: nums = [2,-1,1]
Output: 1
Explanation: 1 and -1 are both the closest numbers to 0, so 1 being larger is returned.
```

**Constraints:**

- `1 <= n <= 1000`
- `-105 <= nums[i] <= 105`

## Hints

- Keep track of the number closest to 0 as you iterate through the array.
- Ensure that if multiple numbers are closest to 0, you store the one with the largest value.

## Similar Questions

- [找到 K 个最接近的元素](https://leetcode.cn/problems/find-k-closest-elements/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def findClosestNumber(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int findClosestNumber(vector<int>& nums) {
        
    }
};
```
