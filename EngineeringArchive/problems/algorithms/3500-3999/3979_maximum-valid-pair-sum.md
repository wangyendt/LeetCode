---
id: "3979"
slug: "maximum-valid-pair-sum"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","enumeration"]
ac_rate: 62.693498452012385
likes: 4
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximum-valid-pair-sum/"
leetcode_com_url: "https://leetcode.com/problems/maximum-valid-pair-sum/"
---

# 3979. 最大有效数对和 / Maximum Valid Pair Sum

## 中文题目

给你一个长度为 `n` 的整数数组 `nums` 和一个整数 `k` 。

如果满足以下条件，则下标对 `(i, j)` 被称为 **有效** 的：

- `0 <= i < j < n`
- `j - i >= k`

返回所有有效对中的 `nums[i] + nums[j]` 的 **最大** 值。

**示例 1：**

**输入：** nums = \[1,3,5,2,8\], k = 2

**输出：** 13

**解释：**

有效对为：

- `(0, 2)`: `nums[0] + nums[2] = 6`
- `(0, 3)`: `nums[0] + nums[3] = 3`
- `(0, 4)`: `nums[0] + nums[4] = 9`
- `(1, 3)`: `nums[1] + nums[3] = 5`
- `(1, 4)`: `nums[1] + nums[4] = 11`
- `(2, 4)`: `nums[2] + nums[4] = 13`

因此，答案为 13 。

**示例 2：**

**输入：** nums = \[5,1,9\], k = 1

**输出：** 14

**解释：**

- 因为 `k = 1` ，每一对都是有效的。
- 最大值由对 `(0, 2)` 取得，为 `nums[0] + nums[2] = 5 + 9 = 14` 。
- 因此，答案为 14 。

**提示：**

- `2 <= n == nums.length <= 105`
- `1 <= nums[i] <= 109`
- `1 <= k <= n - 1`

## English Statement

You are given an integer array `nums` of length `n` and an integer `k`.

A pair of indices `(i, j)` is called **valid** if:

- `0 <= i < j < n`
- `j - i >= k`

Return the **maximum** value of `nums[i] + nums[j]` among all valid pairs.

**Example 1:**

**Input:** nums = \[1,3,5,2,8\], k = 2

**Output:** 13

**Explanation:**

The valid pairs are:

- `(0, 2)`: `nums[0] + nums[2] = 6`
- `(0, 3)`: `nums[0] + nums[3] = 3`
- `(0, 4)`: `nums[0] + nums[4] = 9`
- `(1, 3)`: `nums[1] + nums[3] = 5`
- `(1, 4)`: `nums[1] + nums[4] = 11`
- `(2, 4)`: `nums[2] + nums[4] = 13`

Thus, the answer is 13.​​​​​​​

**Example 2:**

**Input:** nums = \[5,1,9\], k = 1

**Output:** 14

**Explanation:**

- Since `k = 1`, every pair is valid.
- The maximum value is obtained from a pair `(0, 2)`​​​​​​​, which is `nums[0] + nums[2] = 5 + 9 = 14`.
- Thus, the answer is 14.

**Constraints:**

- `2 <= n == nums.length <= 105`
- `1 <= nums[i] <= 109`
- `1 <= k <= n - 1`

## Hints

- For a fixed index `j`, the index `i` can be at most `j - k`.
- Iterate `j` from `k` to `nums.length - 1`, and maintain the maximum value among `nums[0], nums[1], ..., nums[j - k]`.
- Use this maintained maximum as the best possible first element for the pair ending at `j`.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maxValidPairSum(self, nums: list[int], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maxValidPairSum(vector<int>& nums, int k) {
        
    }
};
```
