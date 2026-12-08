---
id: "3811"
slug: "number-of-alternating-xor-partitions"
difficulty: "Medium"
category: "Algorithms"
tags: ["bit-manipulation","array","hash-table","dynamic-programming"]
ac_rate: 42.21484610742306
likes: 11
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/number-of-alternating-xor-partitions/"
leetcode_com_url: "https://leetcode.com/problems/number-of-alternating-xor-partitions/"
---

# 3811. 交替按位异或分割的数目 / Number of Alternating XOR Partitions

## 中文题目

给你一个整数数组 `nums` 以及两个 **互不相同** 的整数 `target1` 和 `target2`。

`nums` 的一个 **分割** 是指将其划分为一个或多个 **连续且非空** 的块，这些块在不重叠的情况下覆盖整个数组。

如果一个分割中各块元素的 **按位异或** 结果在 `target1` 和 `target2` 之间 **交替** 出现，且以 `target1` 开始，则称该分割是 **有效的**。

形式上，对于块 `b1`, `b2`, ... ：

- `XOR(b1) = target1`
- `XOR(b2) = target2`（如果存在）
- `XOR(b3) = target1`，以此类推。

返回 `nums` 的有效分割方案数，结果对 `109 + 7` 取余。

**注意：** 如果单个块的 **按位异或** 结果等于 `target1`，则该分割也是有效的。

**示例 1：**

**输入：** nums = \[2,3,1,4\], target1 = 1, target2 = 5

**输出：** 1

**解释：**

- `[2, 3]` 的异或结果是 1，匹配 `target1`。
- 剩余块 `[1, 4]` 的异或结果是 5，匹配 `target2`。
- 这是唯一有效的交替分割方案，因此答案为 1。

**示例 2：**

**输入：** nums = \[1,0,0\], target1 = 1, target2 = 0

**输出：** 3

**解释：**

- `[1, 0, 0]` 的异或结果是 1，匹配 `target1`。
- `[1]` 和 `[0, 0]` 的异或结果分别是 1 和 0，匹配 `target1` 和 `target2`。
- `[1, 0]` 和 `[0]` 的异或结果分别是 1 和 0，匹配 `target1` 和 `target2`。
- 因此，答案为 3。

**示例 3：**

**输入：** nums = \[7\], target1 = 1, target2 = 7

**输出：** 0

**解释：**

- `[7]` 的异或结果是 7，与 `target1` 不匹配，因此不存在有效的分割方案。

**提示：**

- `1 <= nums.length <= 105`
- `0 <= nums[i], target1, target2 <= 105`
- `target1 != target2`

## English Statement

You are given an integer array `nums` and two **distinct** integers `target1` and `target2`.

A **partition** of `nums` splits it into one or more **contiguous, non-empty** blocks that cover the entire array without overlap.

A partition is **valid** if the **bitwise XOR** of elements in its blocks **alternates** between `target1` and `target2`, starting with `target1`.

Formally, for blocks `b1`, `b2`, …:

- `XOR(b1) = target1`
- `XOR(b2) = target2` (if it exists)
- `XOR(b3) = target1`, and so on.

Return the number of valid partitions of `nums`, modulo `109 + 7`.

**Note:** A single block is valid if its **XOR** equals `target1`.

**Example 1:**

**Input:** nums = \[2,3,1,4\], target1 = 1, target2 = 5

**Output:** 1

**Explanation:**​​​​​​​

- The XOR of `[2, 3]` is 1, which matches `target1`.
- The XOR of the remaining block `[1, 4]` is 5, which matches `target2`.
- This is the only valid alternating partition, so the answer is 1.

**Example 2:**

**Input:** nums = \[1,0,0\], target1 = 1, target2 = 0

**Output:** 3

**Explanation:**

- **​​​​​​​**The XOR of `[1, 0, 0]` is 1, which matches `target1`.
- The XOR of `[1]` and `[0, 0]` are 1 and 0, matching `target1` and `target2`.
- The XOR of `[1, 0]` and `[0]` are 1 and 0, matching `target1` and `target2`.
- Thus, the answer is 3.​​​​​​​

**Example 3:**

**Input:** nums = \[7\], target1 = 1, target2 = 7

**Output:** 0

**Explanation:**

- The XOR of `[7]` is 7, which does not match `target1`, so no valid partition exists.

**Constraints:**

- `1 <= nums.length <= 105`
- `0 <= nums[i], target1, target2 <= 105`
- `target1 != target2`

## Hints

- Use dynamic programming.
- Compute prefix XORs so the XOR of a block `[l..r]` can be obtained as `pref[r] ^ pref[l - 1]`.
- For each position, try ending a block whose XOR equals the expected target, and transition to the next state (alternating between `target1` and `target2`).
- Use a hash map or array indexed by prefix XOR values to efficiently count valid previous split points.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def alternatingXOR(self, nums: List[int], target1: int, target2: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int alternatingXOR(vector<int>& nums, int target1, int target2) {
        
    }
};
```
