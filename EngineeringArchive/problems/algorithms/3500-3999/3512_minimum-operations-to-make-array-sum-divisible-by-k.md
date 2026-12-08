---
id: "3512"
slug: "minimum-operations-to-make-array-sum-divisible-by-k"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","math"]
ac_rate: 89.52882062950323
likes: 16
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-operations-to-make-array-sum-divisible-by-k/"
leetcode_com_url: "https://leetcode.com/problems/minimum-operations-to-make-array-sum-divisible-by-k/"
---

# 3512. 使数组和能被 K 整除的最少操作次数 / Minimum Operations to Make Array Sum Divisible by K

## 中文题目

给你一个整数数组 `nums` 和一个整数 `k`。你可以执行以下操作任意次：

- 选择一个下标 `i`，并将 `nums[i]` 替换为 `nums[i] - 1`。

返回使数组元素之和能被 `k` 整除所需的**最小**操作次数。

**示例 1：**

**输入：** nums = \[3,9,7\], k = 5

**输出：** 4

**解释：**

- 对 `nums[1] = 9` 执行 4 次操作。现在 `nums = [3, 5, 7]`。
- 数组之和为 15，可以被 5 整除。

**示例 2：**

**输入：** nums = \[4,1,3\], k = 4

**输出：** 0

**解释：**

- 数组之和为 8，已经可以被 4 整除。因此不需要操作。

**示例 3：**

**输入：** nums = \[3,2\], k = 6

**输出：** 5

**解释：**

- 对 `nums[0] = 3` 执行 3 次操作，对 `nums[1] = 2` 执行 2 次操作。现在 `nums = [0, 0]`。
- 数组之和为 0，可以被 6 整除。

**提示：**

- `1 <= nums.length <= 1000`
- `1 <= nums[i] <= 1000`
- `1 <= k <= 100`

## English Statement

You are given an integer array `nums` and an integer `k`. You can perform the following operation any number of times:

- Select an index `i` and replace `nums[i]` with `nums[i] - 1`.

Return the **minimum** number of operations required to make the sum of the array divisible by `k`.

**Example 1:**

**Input:** nums = \[3,9,7\], k = 5

**Output:** 4

**Explanation:**

- Perform 4 operations on `nums[1] = 9`. Now, `nums = [3, 5, 7]`.
- The sum is 15, which is divisible by 5.

**Example 2:**

**Input:** nums = \[4,1,3\], k = 4

**Output:** 0

**Explanation:**

- The sum is 8, which is already divisible by 4. Hence, no operations are needed.

**Example 3:**

**Input:** nums = \[3,2\], k = 6

**Output:** 5

**Explanation:**

- Perform 3 operations on `nums[0] = 3` and 2 operations on `nums[1] = 2`. Now, `nums = [0, 0]`.
- The sum is 0, which is divisible by 6.

**Constraints:**

- `1 <= nums.length <= 1000`
- `1 <= nums[i] <= 1000`
- `1 <= k <= 100`

## Hints

- `  sum(nums) % k  `

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minOperations(self, nums: List[int], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minOperations(vector<int>& nums, int k) {
        
    }
};
```
