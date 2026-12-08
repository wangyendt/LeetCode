---
id: "3637"
slug: "trionic-array-i"
difficulty: "Easy"
category: "Algorithms"
tags: ["array"]
ac_rate: 46.79011569416499
likes: 16
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/trionic-array-i/"
leetcode_com_url: "https://leetcode.com/problems/trionic-array-i/"
---

# 3637. 三段式数组 I / Trionic Array I

## 中文题目

给你一个长度为 `n` 的整数数组 `nums`。

如果存在索引 `0 < p < q < n − 1`，使得数组满足以下条件，则称其为 **三段式数组（trionic）**：

- `nums[0...p]` **严格** 递增，
- `nums[p...q]` **严格** 递减，
- `nums[q...n − 1]` **严格** 递增。

如果 `nums` 是三段式数组，返回 `true`；否则，返回 `false`。

**示例 1:**

**输入:** nums = \[1,3,5,4,2,6\]

**输出:** true

**解释:**

选择 `p = 2`, `q = 4`：

- `nums[0...2] = [1, 3, 5]` 严格递增 (`1 < 3 < 5`)。
- `nums[2...4] = [5, 4, 2]` 严格递减 (`5 > 4 > 2`)。
- `nums[4...5] = [2, 6]` 严格递增 (`2 < 6`)。

**示例 2:**

**输入:** nums = \[2,1,3\]

**输出:** false

**解释:**

无法选出能使数组满足三段式要求的 `p` 和 `q` 。

**提示:**

- `3 <= n <= 100`
- `-1000 <= nums[i] <= 1000`

## English Statement

You are given an integer array `nums` of length `n`.

An array is **trionic** if there exist indices `0 < p < q < n − 1` such that:

- `nums[0...p]` is **strictly** increasing,
- `nums[p...q]` is **strictly** decreasing,
- `nums[q...n − 1]` is **strictly** increasing.

Return `true` if `nums` is trionic, otherwise return `false`.

**Example 1:**

**Input:** nums = \[1,3,5,4,2,6\]

**Output:** true

**Explanation:**

Pick `p = 2`, `q = 4`:

- `nums[0...2] = [1, 3, 5]` is strictly increasing (`1 < 3 < 5`).
- `nums[2...4] = [5, 4, 2]` is strictly decreasing (`5 > 4 > 2`).
- `nums[4...5] = [2, 6]` is strictly increasing (`2 < 6`).

**Example 2:**

**Input:** nums = \[2,1,3\]

**Output:** false

**Explanation:**

There is no way to pick `p` and `q` to form the required three segments.

**Constraints:**

- `3 <= n <= 100`
- `-1000 <= nums[i] <= 1000`

## Hints

- Use brute force

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def isTrionic(self, nums: List[int]) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool isTrionic(vector<int>& nums) {
        
    }
};
```
