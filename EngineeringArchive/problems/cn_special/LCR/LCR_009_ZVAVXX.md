---
id: "LCR 009"
slug: "ZVAVXX"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","sliding-window"]
ac_rate: 53.67709068378569
likes: 169
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/ZVAVXX/"
leetcode_com_url: "https://leetcode.com/problems/ZVAVXX/"
---

# LCR 009. 乘积小于 K 的子数组

## 中文题目

给定一个正整数数组 `nums`和整数 `k` ，请找出该数组内乘积小于 `k` 的连续的子数组的个数。

**示例 1：**

```
输入: nums = [10,5,2,6], k = 100
输出: 8
解释: 8 个乘积小于 100 的子数组分别为: [10], [5], [2], [6], [10,5], [5,2], [2,6], [5,2,6]。
需要注意的是 [10,5,2] 并不是乘积小于100的子数组。
```

**示例 2：**

```
输入: nums = [1,2,3], k = 0
输出: 0
```

**提示：**

- `1 <= nums.length <= 3 * 104`
- `1 <= nums[i] <= 1000`
- `0 <= k <= 106`

注意：本题与主站 713 题相同：[https://leetcode.cn/problems/subarray-product-less-than-k/](https://leetcode.cn/problems/subarray-product-less-than-k/)

## English Statement

English description is not available for the problem. Please switch to Chinese.

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def numSubarrayProductLessThanK(self, nums: List[int], k: int) -> int:
```

## C++ Starter Code

```cpp
class Solution {
public:
    int numSubarrayProductLessThanK(vector<int>& nums, int k) {

    }
};
```
