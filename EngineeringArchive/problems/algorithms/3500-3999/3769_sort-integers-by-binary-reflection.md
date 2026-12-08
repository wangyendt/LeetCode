---
id: "3769"
slug: "sort-integers-by-binary-reflection"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","sorting"]
ac_rate: 64.3709241291554
likes: 4
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/sort-integers-by-binary-reflection/"
leetcode_com_url: "https://leetcode.com/problems/sort-integers-by-binary-reflection/"
---

# 3769. 二进制反射排序 / Sort Integers by Binary Reflection

## 中文题目

给你一个整数数组 `nums`。

**二进制反射** 是对一个 **正整数** 的二进制表示按顺序反转（忽略前导零）后，将反转得到的二进制数转为十进制的结果。

请按每个元素的二进制反射值的 **升序** 对数组进行排序。如果两个不同的数字具有相同的二进制反射值，则 **较小** 的原始数字应排在前面。

返回排序后的数组。

**示例 1：**

**输入：** nums = \[4,5,4\]

**输出：** \[4,4,5\]

**解释：**

二进制反射值为：

- 4 -> (二进制) `100` -> (反转) `001` -> 1
- 5 -> (二进制) `101` -> (反转) `101` -> 5
- 4 -> (二进制) `100` -> (反转) `001` -> 1

根据反射值排序为 `[4, 4, 5]`。

**示例 2：**

**输入：** nums = \[3,6,5,8\]

**输出：** \[8,3,6,5\]

**解释：**

二进制反射值为：

- 3 -> (二进制) `11` -> (反转) `11` -> 3
- 6 -> (二进制) `110` -> (反转) `011` -> 3
- 5 -> (二进制) `101` -> (反转) `101` -> 5
- 8 -> (二进制) `1000` -> (反转) `0001` -> 1

根据反射值排序为 `[8, 3, 6, 5]`。  
 注意，3 和 6 的反射值相同，因此需要按原始值的升序排列。

**提示：**

- `1 <= nums.length <= 100`
- `1 <= nums[i] <= 109`

## English Statement

You are given an integer array `nums`.

The **binary reflection** of a **positive** integer is defined as the number obtained by reversing the order of its **binary** digits (ignoring any leading zeros) and interpreting the resulting binary number as a decimal.

Sort the array in **ascending** order based on the binary reflection of each element. If two different numbers have the same binary reflection, the **smaller** original number should appear first.

Return the resulting sorted array.

**Example 1:**

**Input:** nums = \[4,5,4\]

**Output:** \[4,4,5\]

**Explanation:**

Binary reflections are:

- 4 -> (binary) `100` -> (reversed) `001` -> 1
- 5 -> (binary) `101` -> (reversed) `101` -> 5
- 4 -> (binary) `100` -> (reversed) `001` -> 1

Sorting by the reflected values gives `[4, 4, 5]`.

**Example 2:**

**Input:** nums = \[3,6,5,8\]

**Output:** \[8,3,6,5\]

**Explanation:**

Binary reflections are:

- 3 -> (binary) `11` -> (reversed) `11` -> 3
- 6 -> (binary) `110` -> (reversed) `011` -> 3
- 5 -> (binary) `101` -> (reversed) `101` -> 5
- 8 -> (binary) `1000` -> (reversed) `0001` -> 1

Sorting by the reflected values gives `[8, 3, 6, 5]`.  
 Note that 3 and 6 have the same reflection, so we arrange them in increasing order of original value.

**Constraints:**

- `1 <= nums.length <= 100`
- `1 <= nums[i] <= 109`

## Hints

- Simulate and sort as described

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def sortByReflection(self, nums: List[int]) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> sortByReflection(vector<int>& nums) {
        
    }
};
```
