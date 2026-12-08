---
id: "3732"
slug: "maximum-product-of-three-elements-after-one-replacement"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","array","math","sorting"]
ac_rate: 62.002697235333784
likes: 4
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximum-product-of-three-elements-after-one-replacement/"
leetcode_com_url: "https://leetcode.com/problems/maximum-product-of-three-elements-after-one-replacement/"
---

# 3732. 一次替换后的三元素最大乘积 / Maximum Product of Three Elements After One Replacement

## 中文题目

给你一个整数数组 `nums`。

你 **必须** 将数组中的 **恰好一个** 元素替换为范围 `[-105, 105]`（包含边界）内的 **任意** 整数。

在进行这一替换操作后，请确定从修改后的数组中选择 **任意三个互不相同的下标** 对应的元素所能得到的 **最大乘积** 。

返回一个整数，表示可以达到的 **最大乘积** 。

**示例 1：**

**输入：** nums = \[-5,7,0\]

**输出：** 3500000

**解释：**

用 -10<sup>5</sup> 替换 0，可得数组 `[-5, 7, -105]`，其乘积为 `(-5) * 7 * (-105) = 3500000`。最大乘积为 3500000。

**示例 2：**

**输入：** nums = \[-4,-2,-1,-3\]

**输出：** 1200000

**解释：**

有两种方法可以达到最大乘积：

- `[-4, -2, -3]` → 将 -2 替换为 10<sup>5</sup> → 乘积为 `(-4) * 105 * (-3) = 1200000`。
- `[-4, -1, -3]` → 将 -1 替换为 10<sup>5</sup> → 乘积为 `(-4) * 105 * (-3) = 1200000`。

最大乘积为 1200000。

**示例 3：**

**输入：** nums = \[0,10,0\]

**输出：** 0

**解释：**

无论将哪个元素替换为另一个整数，数组始终会包含 0。因此，三个元素的乘积始终为 0，最大乘积为 0。

**提示：**

- `3 <= nums.length <= 105`
- `-105 <= nums[i] <= 105`

## English Statement

You are given an integer array `nums`.

You **must** replace **exactly one** element in the array with **any** integer value in the range `[-105, 105]` (inclusive).

After performing this single replacement, determine the **maximum possible product** of **any three** elements at **distinct indices** from the modified array.

Return an integer denoting the **maximum product** achievable.

**Example 1:**

**Input:** nums = \[-5,7,0\]

**Output:** 3500000

**Explanation:**

Replacing 0 with -10<sup>5</sup> gives the array `[-5, 7, -105]`, which has a product `(-5) * 7 * (-105) = 3500000`. The maximum product is 3500000.

**Example 2:**

**Input:** nums = \[-4,-2,-1,-3\]

**Output:** 1200000

**Explanation:**

Two ways to achieve the maximum product include:

- `[-4, -2, -3]` → replace -2 with 10<sup>5</sup> → product = `(-4) * 105 * (-3) = 1200000`.
- `[-4, -1, -3]` → replace -1 with 10<sup>5</sup> → product = `(-4) * 105 * (-3) = 1200000`.

The maximum product is 1200000.

**Example 3:**

**Input:** nums = \[0,10,0\]

**Output:** 0

**Explanation:**

There is no way to replace an element with another integer and not have a 0 in the array. Hence, the product of all three elements will always be 0, and the maximum product is 0.

**Constraints:**

- `3 <= nums.length <= 105`
- `-105 <= nums[i] <= 105`

## Hints

- The answer is the product of the two largest values in `nums` and `105`.

## Similar Questions

- [三个数的最大乘积](https://leetcode.cn/problems/maximum-product-of-three-numbers/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long maxProduct(vector<int>& nums) {
        
    }
};
```
