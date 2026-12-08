---
id: "3819"
slug: "rotate-non-negative-elements"
difficulty: "Medium"
category: "Algorithms"
tags: []
ac_rate: 53.6691190341445
likes: 1
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/rotate-non-negative-elements/"
leetcode_com_url: "https://leetcode.com/problems/rotate-non-negative-elements/"
---

# 3819. 非负元素轮替 / Rotate Non Negative Elements

## 中文题目

给你一个整数数组 `nums` 和一个整数 `k`。

将数组中 **非负** 元素以循环的方式 **向左** 轮替 `k` 个位置。

所有 **负数** 元素必须保持在它们原来的位置，不进行移动。

轮替后，将 **非负** 元素按照新的顺序放回数组中，仅填充原先包含 **非负** 值的位置，并 **跳过所有负数** 的位置。

返回处理后的数组。

**示例 1：**

**输入：** nums = \[1,-2,3,-4\], k = 3

**输出：** \[3,-2,1,-4\]

**解释：**

- 非负元素按顺序为 `[1, 3]`。
- 以 `k = 3` 进行向左轮替，结果为：

  - `[1, 3] -> [3, 1] -> [1, 3] -> [3, 1]`
- 将它们放回非负值对应的位置，结果为 `[3, -2, 1, -4]`。

**示例 2：**

**输入：** nums = \[-3,-2,7\], k = 1

**输出：** \[-3,-2,7\]

**解释：**

- 非负元素按顺序为 `[7]`。
- 以 `k = 1` 进行向左轮替，结果为 `[7]`。
- 将它们放回非负值对应的位置，结果为 `[-3, -2, 7]`。

**示例 3：**

**输入：** nums = \[5,4,-9,6\], k = 2

**输出：** \[6,5,-9,4\]

**解释：**

- 非负元素按顺序为 `[5, 4, 6]`。
- 以 `k = 2` 进行向左轮替，结果为 `[6, 5, 4]`。
- 将它们放回非负值对应的位置，结果为 `[6, 5, -9, 4]`。

**提示：**

- `1 <= nums.length <= 105`
- `-109 <= nums[i] <= 109`
- `0 <= k <= 105`

## English Statement

You are given an integer array `nums` and an integer `k`.

Rotate only the **non-negative** elements of the array to the **left** by `k` positions, in a cyclic manner.

All **negative** elements must stay in their original positions and must not move.

After rotation, place the **non-negative** elements back into the array in the new order, filling only the positions that originally contained **non-negative** values and **skipping all negative** positions.

Return the resulting array.

**Example 1:**

**Input:** nums = \[1,-2,3,-4\], k = 3

**Output:** \[3,-2,1,-4\]

**Explanation:**​​​​​​​

- The non-negative elements, in order, are `[1, 3]`.
- Left rotation with `k = 3` results in:

  - `[1, 3] -> [3, 1] -> [1, 3] -> [3, 1]`
- Placing them back into the non-negative indices results in `[3, -2, 1, -4]`.

**Example 2:**

**Input:** nums = \[-3,-2,7\], k = 1

**Output:** \[-3,-2,7\]

**Explanation:**

- The non-negative elements, in order, are `[7]`.
- Left rotation with `k = 1` results in `[7]`.
- Placing them back into the non-negative indices results in `[-3, -2, 7]`.

**Example 3:**

**Input:** nums = \[5,4,-9,6\], k = 2

**Output:** \[6,5,-9,4\]

**Explanation:**

- The non-negative elements, in order, are `[5, 4, 6]`.
- Left rotation with `k = 2` results in `[6, 5, 4]`.
- Placing them back into the non-negative indices results in `[6, 5, -9, 4]`.

**Constraints:**

- `1 <= nums.length <= 105`
- `-105 <= nums[i] <= 105`
- `0 <= k <= 105`

## Hints

- Pull out non-negative values and their indices.
- Left-rotate the values by `k` (use `k %= m` where `m` is their count).
- Put the rotated values back into the stored indices; leave negatives as-is and return the array.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def rotateElements(self, nums: List[int], k: int) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> rotateElements(vector<int>& nums, int k) {
        
    }
};
```
