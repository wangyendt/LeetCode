---
id: "3701"
slug: "compute-alternating-sum"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","simulation"]
ac_rate: 88.05
likes: 8
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/compute-alternating-sum/"
leetcode_com_url: "https://leetcode.com/problems/compute-alternating-sum/"
---

# 3701. 计算交替和 / Compute Alternating Sum

## 中文题目

给你一个整数数组 `nums`。

**交替和** 定义为：将 `nums` 中偶数下标位置的元素 **相加** ，**减去** 奇数下标位置的元素。即：`nums[0] - nums[1] + nums[2] - nums[3]...`

返回表示 `nums` 的交替和的整数。

**示例 1：**

**输入：** nums = \[1,3,5,7\]

**输出：** -4

**解释：**

- 偶数下标位置的元素是 `nums[0] = 1` 和 `nums[2] = 5`，因为 0 和 2 是偶数。
- 奇数下标位置的元素是 `nums[1] = 3` 和 `nums[3] = 7`，因为 1 和 3 是奇数。
- 交替和为 `nums[0] - nums[1] + nums[2] - nums[3] = 1 - 3 + 5 - 7 = -4`。

**示例 2：**

**输入：** nums = \[100\]

**输出：** 100

**解释：**

- 唯一的偶数下标位置的元素是 `nums[0] = 100`，因为 0 是偶数。
- 没有奇数下标位置的元素。
- 交替和为 `nums[0] = 100`。

**提示：**

- `1 <= nums.length <= 100`
- `1 <= nums[i] <= 100`

## English Statement

You are given an integer array `nums`.

The **alternating sum** of `nums` is the value obtained by **adding** elements at even indices and **subtracting** elements at odd indices. That is, `nums[0] - nums[1] + nums[2] - nums[3]...`

Return an integer denoting the alternating sum of `nums`.

**Example 1:**

**Input:** nums = \[1,3,5,7\]

**Output:** -4

**Explanation:**

- Elements at even indices are `nums[0] = 1` and `nums[2] = 5` because 0 and 2 are even numbers.
- Elements at odd indices are `nums[1] = 3` and `nums[3] = 7` because 1 and 3 are odd numbers.
- The alternating sum is `nums[0] - nums[1] + nums[2] - nums[3] = 1 - 3 + 5 - 7 = -4`.

**Example 2:**

**Input:** nums = \[100\]

**Output:** 100

**Explanation:**

- The only element at even indices is `nums[0] = 100` because 0 is an even number.
- There are no elements on odd indices.
- The alternating sum is `nums[0] = 100`.

**Constraints:**

- `1 <= nums.length <= 100`
- `1 <= nums[i] <= 100`

## Hints

- Simulate as described

## Similar Questions

- [交替数字和](https://leetcode.cn/problems/alternating-digit-sum/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def alternatingSum(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int alternatingSum(vector<int>& nums) {
        
    }
};
```
