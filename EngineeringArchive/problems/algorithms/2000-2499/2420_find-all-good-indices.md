---
id: "2420"
slug: "find-all-good-indices"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","dynamic-programming","prefix-sum"]
ac_rate: 34.89409499358151
likes: 53
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/find-all-good-indices/"
leetcode_com_url: "https://leetcode.com/problems/find-all-good-indices/"
---

# 2420. 找到所有好下标 / Find All Good Indices

## 中文题目

给你一个大小为 `n` 下标从 **0** 开始的整数数组 `nums` 和一个正整数 `k` 。

对于 `k <= i < n - k` 之间的一个下标 `i` ，如果它满足以下条件，我们就称它为一个 **好** 下标：

- 下标 `i` **之前** 的 `k` 个元素是 **非递增的** 。
- 下标 `i` **之后** 的 `k` 个元素是 **非递减的** 。

按 **升序** 返回所有好下标。

**示例 1：**

```
输入：nums = [2,1,1,1,3,4,1], k = 2
输出：[2,3]
解释：数组中有两个好下标：
- 下标 2 。子数组 [2,1] 是非递增的，子数组 [1,3] 是非递减的。
- 下标 3 。子数组 [1,1] 是非递增的，子数组 [3,4] 是非递减的。
注意，下标 4 不是好下标，因为 [4,1] 不是非递减的。
```

**示例 2：**

```
输入：nums = [2,1,1,2], k = 2
输出：[]
解释：数组中没有好下标。
```

**提示：**

- `n == nums.length`
- `3 <= n <= 105`
- `1 <= nums[i] <= 106`
- `1 <= k <= n / 2`

## English Statement

You are given a **0-indexed** integer array `nums` of size `n` and a positive integer `k`.

We call an index `i` in the range `k <= i < n - k` **good** if the following conditions are satisfied:

- The `k` elements that are just **before** the index `i` are in **non-increasing** order.
- The `k` elements that are just **after** the index `i` are in **non-decreasing** order.

Return *an array of all good indices sorted in **increasing** order*.

**Example 1:**

```
Input: nums = [2,1,1,1,3,4,1], k = 2
Output: [2,3]
Explanation: There are two good indices in the array:
- Index 2. The subarray [2,1] is in non-increasing order, and the subarray [1,3] is in non-decreasing order.
- Index 3. The subarray [1,1] is in non-increasing order, and the subarray [3,4] is in non-decreasing order.
Note that the index 4 is not good because [4,1] is not non-decreasing.
```

**Example 2:**

```
Input: nums = [2,1,1,2], k = 2
Output: []
Explanation: There are no good indices in this array.
```

**Constraints:**

- `n == nums.length`
- `3 <= n <= 105`
- `1 <= nums[i] <= 106`
- `1 <= k <= n / 2`

## Hints

- Iterate over all indices i. How do you quickly check the two conditions?
- Precompute for each index whether the conditions are satisfied on the left and the right of the index. You can do that with two iterations, from left to right and right to left.

## Similar Questions

- [适合野炊的日子](https://leetcode.cn/problems/find-good-days-to-rob-the-bank/) (Medium)
- [一个区间内所有数乘积的缩写](https://leetcode.cn/problems/abbreviating-the-product-of-a-range/) (Hard)
- [统计 K-Big 索引的数量](https://leetcode.cn/problems/count-the-number-of-k-big-indices/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def goodIndices(self, nums: list[int], k: int) -> list[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> goodIndices(vector<int>& nums, int k) {
        
    }
};
```
