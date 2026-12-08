---
id: "2640"
slug: "find-the-score-of-all-prefixes-of-an-array"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","prefix-sum"]
ac_rate: 77.39372268573699
likes: 9
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/find-the-score-of-all-prefixes-of-an-array/"
leetcode_com_url: "https://leetcode.com/problems/find-the-score-of-all-prefixes-of-an-array/"
---

# 2640. 一个数组所有前缀的分数 / Find the Score of All Prefixes of an Array

## 中文题目

定义一个数组 `arr` 的 **转换数组** `conver` 为：

- `conver[i] = arr[i] + max(arr[0..i])`，其中 `max(arr[0..i])` 是满足 `0 <= j <= i` 的所有 `arr[j]` 中的最大值。

定义一个数组 `arr` 的 **分数** 为 `arr` 转换数组中所有元素的和。

给你一个下标从 **0** 开始长度为 `n` 的整数数组 `nums` ，请你返回一个长度为 `n` 的数组 `ans` ，其中 `ans[i]`是前缀 `nums[0..i]` 的分数。

**示例 1：**

```
输入：nums = [2,3,7,5,10]
输出：[4,10,24,36,56]
解释：
对于前缀 [2] ，转换数组为 [4] ，所以分数为 4 。
对于前缀 [2, 3] ，转换数组为 [4, 6] ，所以分数为 10 。
对于前缀 [2, 3, 7] ，转换数组为 [4, 6, 14] ，所以分数为 24 。
对于前缀 [2, 3, 7, 5] ，转换数组为 [4, 6, 14, 12] ，所以分数为 36 。
对于前缀 [2, 3, 7, 5, 10] ，转换数组为 [4, 6, 14, 12, 20] ，所以分数为 56 。
```

**示例 2：**

```
输入：nums = [1,1,2,4,8,16]
输出：[2,4,8,16,32,64]
解释：
对于前缀 [1] ，转换数组为 [2] ，所以分数为 2 。
对于前缀 [1, 1]，转换数组为 [2, 2] ，所以分数为 4 。
对于前缀 [1, 1, 2]，转换数组为 [2, 2, 4] ，所以分数为 8 。
对于前缀 [1, 1, 2, 4]，转换数组为 [2, 2, 4, 8] ，所以分数为 16 。
对于前缀 [1, 1, 2, 4, 8]，转换数组为 [2, 2, 4, 8, 16] ，所以分数为 32 。
对于前缀 [1, 1, 2, 4, 8, 16]，转换数组为 [2, 2, 4, 8, 16, 32] ，所以分数为 64 。
```

**提示：**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 109`

## English Statement

We define the **conversion array** `conver` of an array `arr` as follows:

- `conver[i] = arr[i] + max(arr[0..i])` where `max(arr[0..i])` is the maximum value of `arr[j]` over `0 <= j <= i`.

We also define the **score** of an array `arr` as the sum of the values of the conversion array of `arr`.

Given a **0-indexed** integer array `nums` of length `n`, return *an array* `ans` *of length* `n` *where* `ans[i]` *is the score of the prefix* `nums[0..i]`.

**Example 1:**

```
Input: nums = [2,3,7,5,10]
Output: [4,10,24,36,56]
Explanation: 
For the prefix [2], the conversion array is [4] hence the score is 4
For the prefix [2, 3], the conversion array is [4, 6] hence the score is 10
For the prefix [2, 3, 7], the conversion array is [4, 6, 14] hence the score is 24
For the prefix [2, 3, 7, 5], the conversion array is [4, 6, 14, 12] hence the score is 36
For the prefix [2, 3, 7, 5, 10], the conversion array is [4, 6, 14, 12, 20] hence the score is 56
```

**Example 2:**

```
Input: nums = [1,1,2,4,8,16]
Output: [2,4,8,16,32,64]
Explanation: 
For the prefix [1], the conversion array is [2] hence the score is 2
For the prefix [1, 1], the conversion array is [2, 2] hence the score is 4
For the prefix [1, 1, 2], the conversion array is [2, 2, 4] hence the score is 8
For the prefix [1, 1, 2, 4], the conversion array is [2, 2, 4, 8] hence the score is 16
For the prefix [1, 1, 2, 4, 8], the conversion array is [2, 2, 4, 8, 16] hence the score is 32
For the prefix [1, 1, 2, 4, 8, 16], the conversion array is [2, 2, 4, 8, 16, 32] hence the score is 64
```

**Constraints:**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 109`

## Hints

- Keep track of the prefix maximum of the array
- Establish a relationship between ans\[i\] and ans\[i-1\]
- for 0 < i < n, ans\[i\] = ans\[i-1\]+conver\[i\]. In other words, array ans is the prefix sum array of the conversion array

## Similar Questions

- [每一个查询的最大美丽值](https://leetcode.cn/problems/most-beautiful-item-for-each-query/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def findPrefixScore(self, nums: List[int]) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<long long> findPrefixScore(vector<int>& nums) {
        
    }
};
```
