---
id: "209"
slug: "minimum-size-subarray-sum"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","binary-search","prefix-sum","sliding-window"]
ac_rate: 47.6009649128585
likes: 2768
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/minimum-size-subarray-sum/"
leetcode_com_url: "https://leetcode.com/problems/minimum-size-subarray-sum/"
---

# 209. 长度最小的子数组 / Minimum Size Subarray Sum

## 中文题目

给定一个含有 `n` 个正整数的数组和一个正整数 `target` **。**

找出该数组中满足其总和大于等于 `target` 的长度最小的 **子数组** `[numsl, numsl+1, ..., numsr-1, numsr]` ，并返回其长度**。**如果不存在符合条件的子数组，返回 `0` 。

**示例 1：**

```
输入：target = 7, nums = [2,3,1,2,4,3]
输出：2
解释：子数组 [4,3] 是该条件下的长度最小的子数组。
```

**示例 2：**

```
输入：target = 4, nums = [1,4,4]
输出：1
```

**示例 3：**

```
输入：target = 11, nums = [1,1,1,1,1,1,1,1]
输出：0
```

**提示：**

- `1 <= target <= 109`
- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 104`

**进阶：**

- 如果你已经实现 `O(n)` 时间复杂度的解法, 请尝试设计一个 `O(n log(n))` 时间复杂度的解法。

## English Statement

Given an array of positive integers `nums` and a positive integer `target`, return *the **minimal length** of a* *subarray* *whose sum is greater than or equal to* `target`. If there is no such subarray, return `0` instead.

**Example 1:**

```
Input: target = 7, nums = [2,3,1,2,4,3]
Output: 2
Explanation: The subarray [4,3] has the minimal length under the problem constraint.
```

**Example 2:**

```
Input: target = 4, nums = [1,4,4]
Output: 1
```

**Example 3:**

```
Input: target = 11, nums = [1,1,1,1,1,1,1,1]
Output: 0
```

**Constraints:**

- `1 <= target <= 109`
- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 104`

**Follow up:** If you have figured out the `O(n)` solution, try coding another solution of which the time complexity is `O(n log(n))`.

## Hints

_No hints available._

## Similar Questions

- [最小覆盖子串](https://leetcode.cn/problems/minimum-window-substring/) (Hard)
- [和等于 k 的最长子数组长度](https://leetcode.cn/problems/maximum-size-subarray-sum-equals-k/) (Medium)
- [最长重复子数组](https://leetcode.cn/problems/maximum-length-of-repeated-subarray/) (Medium)
- [将 x 减到 0 的最小操作数](https://leetcode.cn/problems/minimum-operations-to-reduce-x-to-zero/) (Medium)
- [半径为 k 的子数组平均值](https://leetcode.cn/problems/k-radius-subarray-averages/) (Medium)
- [K 次增加后的最大乘积](https://leetcode.cn/problems/maximum-product-after-k-increments/) (Medium)
- [或值至少为 K 的最短子数组 I](https://leetcode.cn/problems/shortest-subarray-with-or-at-least-k-i/) (Easy)
- [最小正和子数组](https://leetcode.cn/problems/minimum-positive-sum-subarray/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minSubArrayLen(int target, vector<int>& nums) {
        
    }
};
```
