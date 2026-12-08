---
id: "2233"
slug: "maximum-product-after-k-increments"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","array","heap-priority-queue"]
ac_rate: 40.506602576219926
likes: 45
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/maximum-product-after-k-increments/"
leetcode_com_url: "https://leetcode.com/problems/maximum-product-after-k-increments/"
---

# 2233. K 次增加后的最大乘积 / Maximum Product After K Increments

## 中文题目

给你一个非负整数数组 `nums` 和一个整数 `k` 。每次操作，你可以选择 `nums` 中 **任一** 元素并将它 **增加** `1` 。

请你返回 **至多** `k` 次操作后，能得到的 `nums`的 **最大乘积** 。由于答案可能很大，请你将答案对 `109 + 7` 取余后返回。

**示例 1：**

```
输入：nums = [0,4], k = 5
输出：20
解释：将第一个数增加 5 次。
得到 nums = [5, 4] ，乘积为 5 * 4 = 20 。
可以证明 20 是能得到的最大乘积，所以我们返回 20 。
存在其他增加 nums 的方法，也能得到最大乘积。
```

**示例 2：**

```
输入：nums = [6,3,3,2], k = 2
输出：216
解释：将第二个数增加 1 次，将第四个数增加 1 次。
得到 nums = [6, 4, 3, 3] ，乘积为 6 * 4 * 3 * 3 = 216 。
可以证明 216 是能得到的最大乘积，所以我们返回 216 。
存在其他增加 nums 的方法，也能得到最大乘积。
```

**提示：**

- `1 <= nums.length, k <= 105`
- `0 <= nums[i] <= 106`

## English Statement

You are given an array of non-negative integers `nums` and an integer `k`. In one operation, you may choose **any** element from `nums` and **increment** it by `1`.

Return *the **maximum** **product** of* `nums` *after **at most*** `k` *operations.* Since the answer may be very large, return it **modulo** `109 + 7`. Note that you should maximize the product before taking the modulo.

**Example 1:**

```
Input: nums = [0,4], k = 5
Output: 20
Explanation: Increment the first number 5 times.
Now nums = [5, 4], with a product of 5 * 4 = 20.
It can be shown that 20 is maximum product possible, so we return 20.
Note that there may be other ways to increment nums to have the maximum product.
```

**Example 2:**

```
Input: nums = [6,3,3,2], k = 2
Output: 216
Explanation: Increment the second number 1 time and increment the fourth number 1 time.
Now nums = [6, 4, 3, 3], with a product of 6 * 4 * 3 * 3 = 216.
It can be shown that 216 is maximum product possible, so we return 216.
Note that there may be other ways to increment nums to have the maximum product.
```

**Constraints:**

- `1 <= nums.length, k <= 105`
- `0 <= nums[i] <= 106`

## Hints

- If you can increment only once, which number should you increment?
- We should always prioritize the smallest number. What kind of data structure could we use?
- Use a min heap to hold all the numbers. Each time we do an operation, replace the top of the heap x by x + 1.

## Similar Questions

- [长度最小的子数组](https://leetcode.cn/problems/minimum-size-subarray-sum/) (Medium)
- [使数组唯一的最小增量](https://leetcode.cn/problems/minimum-increment-to-make-array-unique/) (Medium)
- [最少操作使数组递增](https://leetcode.cn/problems/minimum-operations-to-make-the-array-increasing/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def maximumProduct(self, nums: list[int], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maximumProduct(vector<int>& nums, int k) {
        
    }
};
```
