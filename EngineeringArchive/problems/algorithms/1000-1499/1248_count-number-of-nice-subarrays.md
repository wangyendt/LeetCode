---
id: "1248"
slug: "count-number-of-nice-subarrays"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","hash-table","math","prefix-sum","sliding-window"]
ac_rate: 63.23982129043462
likes: 345
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/count-number-of-nice-subarrays/"
leetcode_com_url: "https://leetcode.com/problems/count-number-of-nice-subarrays/"
---

# 1248. 统计「优美子数组」 / Count Number of Nice Subarrays

## 中文题目

给你一个整数数组 `nums` 和一个整数 `k`。如果某个连续子数组中恰好有 `k` 个奇数数字，我们就认为这个子数组是「**优美子数组**」。

请返回这个数组中 **「优美子数组」** 的数目。

**示例 1：**

```
输入：nums = [1,1,2,1,1], k = 3
输出：2
解释：包含 3 个奇数的子数组是 [1,1,2,1] 和 [1,2,1,1] 。
```

**示例 2：**

```
输入：nums = [2,4,6], k = 1
输出：0
解释：数列中不包含任何奇数，所以不存在优美子数组。
```

**示例 3：**

```
输入：nums = [2,2,2,1,2,2,1,2,2,2], k = 2
输出：16
```

**提示：**

- `1 <= nums.length <= 50000`
- `1 <= nums[i] <= 10^5`
- `1 <= k <= nums.length`

## English Statement

Given an array of integers `nums` and an integer `k`. A continuous subarray is called **nice** if there are `k` odd numbers on it.

Return *the number of **nice** sub-arrays*.

**Example 1:**

```
Input: nums = [1,1,2,1,1], k = 3
Output: 2
Explanation: The only sub-arrays with 3 odd numbers are [1,1,2,1] and [1,2,1,1].
```

**Example 2:**

```
Input: nums = [2,4,6], k = 1
Output: 0
Explanation: There are no odd numbers in the array.
```

**Example 3:**

```
Input: nums = [2,2,2,1,2,2,1,2,2,2], k = 2
Output: 16
```

**Constraints:**

- `1 <= nums.length <= 50000`
- `1 <= nums[i] <= 10^5`
- `1 <= k <= nums.length`

## Hints

- After replacing each even by zero and every odd by one can we use prefix sum to find answer ?
- Can we use two pointers to count number of sub-arrays ?
- Can we store the indices of odd numbers and for each k indices count the number of sub-arrays that contains them ?

## Similar Questions

- [含最多 K 个可整除元素的子数组](https://leetcode.cn/problems/k-divisible-elements-subarrays/) (Medium)
- [统计定界子数组的数目](https://leetcode.cn/problems/count-subarrays-with-fixed-bounds/) (Hard)
- [将数组划分成若干好子数组的方式](https://leetcode.cn/problems/ways-to-split-array-into-good-subarrays/) (Medium)
- [统计趣味子数组的数目](https://leetcode.cn/problems/count-of-interesting-subarrays/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def numberOfSubarrays(self, nums: list[int], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int numberOfSubarrays(vector<int>& nums, int k) {
        
    }
};
```
