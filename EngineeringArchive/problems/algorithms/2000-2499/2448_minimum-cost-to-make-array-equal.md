---
id: "2448"
slug: "minimum-cost-to-make-array-equal"
difficulty: "Hard"
category: "Algorithms"
tags: ["greedy","array","binary-search","prefix-sum","sorting"]
ac_rate: 39.55159674072574
likes: 63
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/minimum-cost-to-make-array-equal/"
leetcode_com_url: "https://leetcode.com/problems/minimum-cost-to-make-array-equal/"
---

# 2448. 使数组相等的最小开销 / Minimum Cost to Make Array Equal

## 中文题目

给你两个下标从 **0** 开始的数组 `nums` 和 `cost` ，分别包含 `n` 个 **正** 整数。

你可以执行下面操作 **任意** 次：

- 将 `nums` 中 **任意** 元素增加或者减小 `1` 。

对第 `i` 个元素执行一次操作的开销是 `cost[i]` 。

请你返回使 `nums` 中所有元素 **相等** 的 **最少** 总开销。

**示例 1：**

```
输入：nums = [1,3,5,2], cost = [2,3,1,14]
输出：8
解释：我们可以执行以下操作使所有元素变为 2 ：
- 增加第 0 个元素 1 次，开销为 2 。
- 减小第 1 个元素 1 次，开销为 3 。
- 减小第 2 个元素 3 次，开销为 1 + 1 + 1 = 3 。
总开销为 2 + 3 + 3 = 8 。
这是最小开销。
```

**示例 2：**

```
输入：nums = [2,2,2,2,2], cost = [4,2,8,1,3]
输出：0
解释：数组中所有元素已经全部相等，不需要执行额外的操作。
```

**提示：**

- `n == nums.length == cost.length`
- `1 <= n <= 105`
- `1 <= nums[i], cost[i] <= 106`
- 测试用例确保输出不超过 2<sup>53</sup>-1。

## English Statement

You are given two **0-indexed** arrays `nums` and `cost` consisting each of `n` **positive** integers.

You can do the following operation **any** number of times:

- Increase or decrease **any** element of the array `nums` by `1`.

The cost of doing one operation on the `ith` element is `cost[i]`.

Return *the **minimum** total cost such that all the elements of the array* `nums` *become **equal***.

**Example 1:**

```
Input: nums = [1,3,5,2], cost = [2,3,1,14]
Output: 8
Explanation: We can make all the elements equal to 2 in the following way:
- Increase the 0th element one time. The cost is 2.
- Decrease the 1st element one time. The cost is 3.
- Decrease the 2nd element three times. The cost is 1 + 1 + 1 = 3.
The total cost is 2 + 3 + 3 = 8.
It can be shown that we cannot make the array equal with a smaller cost.
```

**Example 2:**

```
Input: nums = [2,2,2,2,2], cost = [4,2,8,1,3]
Output: 0
Explanation: All the elements are already equal, so no operations are needed.
```

**Constraints:**

- `n == nums.length == cost.length`
- `1 <= n <= 105`
- `1 <= nums[i], cost[i] <= 106`
- Test cases are generated in a way that the output doesn't exceed 2<sup>53</sup>-1

## Hints

- Changing the elements into one of the numbers already existing in the array nums is optimal.
- Try finding the cost of changing the array into each element, and return the minimum value.

## Similar Questions

- [最小操作次数使数组元素相等 II](https://leetcode.cn/problems/minimum-moves-to-equal-array-elements-ii/) (Medium)
- [两个回文子字符串长度的最大乘积](https://leetcode.cn/problems/maximum-product-of-the-length-of-two-palindromic-substrings/) (Hard)
- [装满杯子需要的最短总时长](https://leetcode.cn/problems/minimum-amount-of-time-to-fill-cups/) (Easy)
- [使数组元素全部相等的最少操作次数](https://leetcode.cn/problems/minimum-operations-to-make-all-array-elements-equal/) (Medium)
- [使数组成为等数数组的最小代价](https://leetcode.cn/problems/minimum-cost-to-make-array-equalindromic/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def minCost(self, nums: List[int], cost: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long minCost(vector<int>& nums, vector<int>& cost) {
        
    }
};
```
