---
id: "4065"
slug: "rearrange-array-by-removing-distinct-values"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","hash-table","counting","ordered-set","sorting","simulation","heap-priority-queue"]
ac_rate: 82.09021884769987
likes: 2
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/rearrange-array-by-removing-distinct-values/"
leetcode_com_url: "https://leetcode.com/problems/rearrange-array-by-removing-distinct-values/"
---

# 4065. 移除不同值重排数组 / Rearrange Array by Removing Distinct Values

## 中文题目

给你一个整数数组 `nums`。

初始时，你有一个 **空** 数组 `ans`。重复执行以下操作，直到 `nums` 变为 **空** ：

- 找出当前 `nums` 中 **所有不同** 的值。
- 将当前 `nums` 中每个 **不同** 的值各移除**一个**，并按 **升序** 将这些值依次添加到 `ans` 中。

返回数组 `ans`。

**示例 1：**

**输入：** nums = \[3,1,3,2,1,3\]

**输出：** \[1,2,3,1,3,3\]

**解释：**

| 操作 | 添加到 `ans` 的值 | 操作后的 `nums` | 操作后的 `ans` |
| --- | --- | --- | --- |
| 1 | 1, 2, 3 | `[3, 1, 3]` | `[1, 2, 3]` |
| 2 | 1, 3 | `[3]` | `[1, 2, 3, 1, 3]` |
| 3 | 3 | `[]` | `[1, 2, 3, 1, 3, 3]` |

此时 `nums` 已为空，因此答案为 `[1, 2, 3, 1, 3, 3]`。

**示例 2：**

**输入：** nums = \[7,7,4,4,4\]

**输出：** \[4,7,4,7,4\]

**解释：**

| 操作 | 添加到 `ans` 的值 | 操作后的 `nums` | 操作后的 `ans` |
| --- | --- | --- | --- |
| 1 | 4, 7 | `[7, 4, 4]` | `[4, 7]` |
| 2 | 4, 7 | `[4]` | `[4, 7, 4, 7]` |
| 3 | 4 | `[]` | `[4, 7, 4, 7, 4]` |

此时 `nums` 已为空，因此答案为 `[4, 7, 4, 7, 4]`。

**提示：**

- `1 <= nums.length <= 100`
- `1 <= nums[i] <= 100`

## English Statement

You are given an integer array `nums`.

You start with an **empty** array `ans`. Repeat the following operation until `nums` is **empty**:

- Identify **all** **distinct** values currently present in `nums`.
- Remove **one** occurrence of every **distinct** value currently in `nums`, and append those values to `ans` in **ascending** order.

Return the array `ans`.

**Example 1:**

**Input:** nums = \[3,1,3,2,1,3\]

**Output:** \[1,2,3,1,3,3\]

**Explanation:**

| Operation | Appended to `ans` | `nums` after | `ans` after |
| --- | --- | --- | --- |
| 1 | 1, 2, 3 | `[3, 1, 3]` | `[1, 2, 3]` |
| 2 | 1, 3 | `[3]` | `[1, 2, 3, 1, 3]` |
| 3 | 3 | `[]` | `[1, 2, 3, 1, 3, 3]` |

`nums` is now empty, so the answer is `[1, 2, 3, 1, 3, 3]`.

**Example 2:**

**Input:** nums = \[7,7,4,4,4\]

**Output:** \[4,7,4,7,4\]

**Explanation:**

| Operation | Appended to `ans` | `nums` after | `ans` after |
| --- | --- | --- | --- |
| 1 | 4, 7 | `[7, 4, 4]` | `[4, 7]` |
| 2 | 4, 7 | `[4]` | `[4, 7, 4, 7]` |
| 3 | 4 | `[]` | `[4, 7, 4, 7, 4]` |

`nums` is now empty, so the answer is `[4, 7, 4, 7, 4]`.

**Constraints:**

- `1 <= nums.length <= 100`
- `1 <= nums[i] <= 100`

## Hints

- **1a (Frequency Counting)**: Count how many times each value appears.
- **1b (Frequency Counting)**: In each round, visit the values in ascending order, append each value with a positive remaining count, and decrease its count.
- **2a (Sorting)**: Assign each occurrence of a value its occurrence number among copies of that value. This number determines the round in which it is appended.
- **2b (Sorting)**: Sort the occurrences first by their round number, then by their value.

## Similar Questions

- [转换二维数组](https://leetcode.cn/problems/convert-an-array-into-a-2d-array-with-conditions/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def rearrangeArray(self, nums: list[int]) -> list[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> rearrangeArray(vector<int>& nums) {
        
    }
};
```
