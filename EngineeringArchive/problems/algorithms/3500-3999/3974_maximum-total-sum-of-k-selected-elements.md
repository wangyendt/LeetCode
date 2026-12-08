---
id: "3974"
slug: "maximum-total-sum-of-k-selected-elements"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","array","sorting"]
ac_rate: 60.533413245430026
likes: 1
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximum-total-sum-of-k-selected-elements/"
leetcode_com_url: "https://leetcode.com/problems/maximum-total-sum-of-k-selected-elements/"
---

# 3974. K 个元素的最大总和 / Maximum Total Sum of K Selected Elements

## 中文题目

给你一个整数数组 `nums`，以及两个整数 `k` 和 `mul`。

从 `nums` 中选出 **恰好** `k` 个元素。你可以按照任意顺序逐个处理这些元素。

对于每个被选择的元素，都可以 **独立地** 选择以下两种操作之一：

- 将该元素的值 **加** 到总和中；或
- 将该元素乘以 `mul` 的 **当前** 值，并将结果 **加** 到总和中。

每处理一个被选择的元素后，无论选择哪种操作，`mul` 都会 **减少** 1。`mul` 的当前值可能变为 0 或负数。

返回一个整数，表示可能得到的 **最大** 总和。

**示例 1：**

**输入：** nums = \[6,1,2,9\], k = 3, mul = 2

**输出：** 26

**解释：**

一种最优方式如下：

- 一种最优选择是 `nums[3] = 9`、`nums[0] = 6` 和 `nums[2] = 2`。
- 先处理 `nums[3] = 9`：选择乘法，因此贡献 `9 * 2 = 18`。此时，`mul` 变为 1。
- 接着处理 `nums[0] = 6`：选择乘法，因此贡献 `6 * 1 = 6`。此时，`mul` 变为 0。
- 最后处理 `nums[2] = 2`：选择直接相加，因此贡献 2。
- 总和为 `18 + 6 + 2 = 26`。

**示例 2：**

**输入：** nums = \[3,7,5,2\], k = 2, mul = 4

**输出：** 43

**解释：**

一种最优方式如下：

- 一种最优选择是 `nums[1] = 7` 和 `nums[2] = 5`。
- 先处理 `nums[1] = 7`：选择乘法，因此贡献 `7 * 4 = 28`。此时，`mul` 变为 3。
- 接着处理 `nums[2] = 5`：选择乘法，因此贡献 `5 * 3 = 15`。
- 总和为 `28 + 15 = 43`。

**示例 3：**

**输入：** nums = \[4,4\], k = 1, mul = 1

**输出：** 4

**解释：**

一种最优方式如下：

- 一种最优选择是 `nums[0] = 4`。
- 处理 `nums[0] = 4`：选择乘法，因此贡献 `4 * 1 = 4`。
- 总和为 4。

**提示：**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 105`
- `1 <= k <= nums.length`
- `1 <= mul <= 105`

## English Statement

You are given an integer array `nums` and two integers `k` and `mul`.

Select **exactly** `k` elements from `nums`. Process these elements one by one in any order you choose.

For each selected element, **independently** choose one of the following:

- **Add** the element's value to the total sum, or
- **Multiply** the element by the **current** value of `mul` and **add** the result to the total sum.

After processing each selected element, `mul` **decreases** by 1, regardless of which option was chosen. The current value of `mul` may become 0 or negative.

Return an integer denoting the **maximum** possible total sum.

**Example 1:**

**Input:** nums = \[6,1,2,9\], k = 3, mul = 2

**Output:** 26

**Explanation:**

One optimal way:

- One optimal selection is `nums[3] = 9`, `nums[0] = 6`, and `nums[2] = 2`.
- Process `nums[3] = 9` first: choose multiplication, so it contributes `9 * 2 = 18`. Now, `mul` becomes 1.
- Process `nums[0] = 6` next: choose multiplication, so it contributes `6 * 1 = 6`. Now, `mul` becomes 0.
- Process `nums[2] = 2` last: choose addition, so it contributes 2.
- The total sum is `18 + 6 + 2 = 26`.

**Example 2:**

**Input:** nums = \[3,7,5,2\], k = 2, mul = 4

**Output:** 43

**Explanation:**

One optimal way:

- One optimal selection is `nums[1] = 7` and `nums[2] = 5`.
- Process `nums[1] = 7` first: choose multiplication, so it contributes `7 * 4 = 28`. Now, `mul` becomes 3.
- Process `nums[2] = 5` next: choose multiplication, so it contributes `5 * 3 = 15`.
- The total sum is `28 + 15 = 43`.

**Example 3:**

**Input:** nums = \[4,4\], k = 1, mul = 1

**Output:** 4

**Explanation:**

One optimal way:

- One optimal selection is `nums[0] = 4`.
- Process `nums[0] = 4`: choose multiplication, so it contributes `4 * 1 = 4`.
- The total sum is 4.

**Constraints:**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 105`
- `1 <= k <= nums.length`
- `1 <= mul <= 105`

## Hints

- Suppose the selected elements are fixed. Which elements should be multiplied, and in what order should they be processed?
- Since every `nums[i]` is positive, multiplying by a current value greater than 1 is always at least as good as adding normally.
- Only the first `min(k, mul - 1)` processed elements should be multiplied. All remaining selected elements should be added normally.
- Choose the largest `k` elements of `nums`, and pair the largest selected elements with the largest multipliers.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maxSum(self, nums: list[int], k: int, mul: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long maxSum(vector<int>& nums, int k, int mul) {
        
    }
};
```
