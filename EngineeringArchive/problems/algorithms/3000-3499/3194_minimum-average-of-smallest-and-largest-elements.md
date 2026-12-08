---
id: "3194"
slug: "minimum-average-of-smallest-and-largest-elements"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","two-pointers","sorting"]
ac_rate: 85.1417014034482
likes: 28
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-average-of-smallest-and-largest-elements/"
leetcode_com_url: "https://leetcode.com/problems/minimum-average-of-smallest-and-largest-elements/"
---

# 3194. 最小元素和最大元素的最小平均值 / Minimum Average of Smallest and Largest Elements

## 中文题目

你有一个初始为空的浮点数数组 `averages`。另给你一个包含 `n` 个整数的数组 `nums`，其中 `n` 为偶数。

你需要重复以下步骤 `n / 2` 次：

- 从 `nums` 中移除 **最小** 的元素 `minElement` 和 **最大** 的元素 `maxElement`。
- 将 `(minElement + maxElement) / 2` 加入到 `averages` 中。

返回 `averages` 中的 **最小** 元素。

**示例 1：**

**输入：** nums = \[7,8,3,4,15,13,4,1\]

**输出：** 5.5

**解释：**

| 步骤 | nums | averages |
| --- | --- | --- |
| 0 | \[7,8,3,4,15,13,4,1\] | \[\] |
| 1 | \[7,8,3,4,13,4\] | \[8\] |
| 2 | \[7,8,4,4\] | \[8,8\] |
| 3 | \[7,4\] | \[8,8,6\] |
| 4 | \[\] | \[8,8,6,5.5\] |

返回 averages 中最小的元素，即 5.5。

**示例 2：**

**输入：** nums = \[1,9,8,3,10,5\]

**输出：** 5.5

**解释：**

| 步骤 | nums | averages |
| --- | --- | --- |
| 0 | \[1,9,8,3,10,5\] | \[\] |
| 1 | \[9,8,3,5\] | \[5.5\] |
| 2 | \[8,5\] | \[5.5,6\] |
| 3 | \[\] | \[5.5,6,6.5\] |

**示例 3：**

**输入：** nums = \[1,2,3,7,8,9\]

**输出：** 5.0

**解释：**

| 步骤 | nums | averages |
| --- | --- | --- |
| 0 | \[1,2,3,7,8,9\] | \[\] |
| 1 | \[2,3,7,8\] | \[5\] |
| 2 | \[3,7\] | \[5,5\] |
| 3 | \[\] | \[5,5,5\] |

**提示：**

- `2 <= n == nums.length <= 50`
- `n` 为偶数。
- `1 <= nums[i] <= 50`

## English Statement

You have an array of floating point numbers `averages` which is initially empty. You are given an array `nums` of `n` integers where `n` is even.

You repeat the following procedure `n / 2` times:

- Remove the **smallest** element, `minElement`, and the **largest** element `maxElement`, from `nums`.
- Add `(minElement + maxElement) / 2` to `averages`.

Return the **minimum** element in `averages`.

**Example 1:**

**Input:** nums = \[7,8,3,4,15,13,4,1\]

**Output:** 5.5

**Explanation:**

| step | nums | averages |
| --- | --- | --- |
| 0 | \[7,8,3,4,15,13,4,1\] | \[\] |
| 1 | \[7,8,3,4,13,4\] | \[8\] |
| 2 | \[7,8,4,4\] | \[8,8\] |
| 3 | \[7,4\] | \[8,8,6\] |
| 4 | \[\] | \[8,8,6,5.5\] |

The smallest element of averages, 5.5, is returned.

**Example 2:**

**Input:** nums = \[1,9,8,3,10,5\]

**Output:** 5.5

**Explanation:**

| step | nums | averages |
| --- | --- | --- |
| 0 | \[1,9,8,3,10,5\] | \[\] |
| 1 | \[9,8,3,5\] | \[5.5\] |
| 2 | \[8,5\] | \[5.5,6\] |
| 3 | \[\] | \[5.5,6,6.5\] |

**Example 3:**

**Input:** nums = \[1,2,3,7,8,9\]

**Output:** 5.0

**Explanation:**

| step | nums | averages |
| --- | --- | --- |
| 0 | \[1,2,3,7,8,9\] | \[\] |
| 1 | \[2,3,7,8\] | \[5\] |
| 2 | \[3,7\] | \[5,5\] |
| 3 | \[\] | \[5,5,5\] |

**Constraints:**

- `2 <= n == nums.length <= 50`
- `n` is even.
- `1 <= nums[i] <= 50`

## Hints

- If `nums` is sorted, then the elements of `averages` are `(nums[i] + nums[n - i - 1]) / 2` for all `i < n / 2`.

## Similar Questions

- [不同的平均值数目](https://leetcode.cn/problems/number-of-distinct-averages/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def minimumAverage(self, nums: List[int]) -> float:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    double minimumAverage(vector<int>& nums) {
        
    }
};
```
