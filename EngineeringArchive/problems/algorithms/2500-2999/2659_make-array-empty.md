---
id: "2659"
slug: "make-array-empty"
difficulty: "Hard"
category: "Algorithms"
tags: ["greedy","binary-indexed-tree","segment-tree","array","binary-search","ordered-set","sorting"]
ac_rate: 42.809329568036816
likes: 46
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/make-array-empty/"
leetcode_com_url: "https://leetcode.com/problems/make-array-empty/"
---

# 2659. 将数组清空 / Make Array Empty

## 中文题目

给你一个包含若干 **互不相同** 整数的数组 `nums` ，你需要执行以下操作 **直到****数组为空** ：

- 如果数组中第一个元素是当前数组中的 **最小值** ，则删除它。
- 否则，将第一个元素移动到数组的 **末尾** 。

请你返回需要多少个操作使 `nums` 为空。

**示例 1：**

```
输入：nums = [3,4,-1]
输出：5
```

| Operation | Array |
| --- | --- |
| 1 | \[4, -1, 3\] |
| 2 | \[-1, 3, 4\] |
| 3 | \[3, 4\] |
| 4 | \[4\] |
| 5 | \[\] |

**示例 2：**

```
输入：nums = [1,2,4,3]
输出：5
```

| Operation | Array |
| --- | --- |
| 1 | \[2, 4, 3\] |
| 2 | \[4, 3\] |
| 3 | \[3, 4\] |
| 4 | \[4\] |
| 5 | \[\] |

**示例 3：**

```
输入：nums = [1,2,3]
输出：3
```

| Operation | Array |
| --- | --- |
| 1 | \[2, 3\] |
| 2 | \[3\] |
| 3 | \[\] |

**提示：**

- `1 <= nums.length <= 105`
- `-109 <= nums[i] <= 109`
- `nums` 中的元素 **互不相同** 。

## English Statement

You are given an integer array `nums` containing **distinct** numbers, and you can perform the following operations **until the array is empty**:

- If the first element has the **smallest** value, remove it
- Otherwise, put the first element at the **end** of the array.

Return *an integer denoting the number of operations it takes to make* `nums` *empty.*

**Example 1:**

```
Input: nums = [3,4,-1]
Output: 5
```

| Operation | Array |
| --- | --- |
| 1 | \[4, -1, 3\] |
| 2 | \[-1, 3, 4\] |
| 3 | \[3, 4\] |
| 4 | \[4\] |
| 5 | \[\] |

**Example 2:**

```
Input: nums = [1,2,4,3]
Output: 5
```

| Operation | Array |
| --- | --- |
| 1 | \[2, 4, 3\] |
| 2 | \[4, 3\] |
| 3 | \[3, 4\] |
| 4 | \[4\] |
| 5 | \[\] |

**Example 3:**

```
Input: nums = [1,2,3]
Output: 3
```

| Operation | Array |
| --- | --- |
| 1 | \[2, 3\] |
| 2 | \[3\] |
| 3 | \[\] |

**Constraints:**

- `1 <= nums.length <= 105`
- `-109 <= nums[i] <= 109`
- All values in `nums` are **distinct**.

## Hints

- Understand the order in which the indices are removed from the array.
- We don’t really need to delete or move the elements, only the array length matters.
- Upon removing an index, decide how many steps it takes to move to the next one.
- Use a data structure to speed up the calculation.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def countOperationsToEmptyArray(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long countOperationsToEmptyArray(vector<int>& nums) {
        
    }
};
```
