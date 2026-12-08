---
id: "3447"
slug: "assign-elements-to-groups-with-constraints"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","hash-table"]
ac_rate: 37.096774193548384
likes: 9
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/assign-elements-to-groups-with-constraints/"
leetcode_com_url: "https://leetcode.com/problems/assign-elements-to-groups-with-constraints/"
---

# 3447. 将元素分配给有约束条件的组 / Assign Elements to Groups with Constraints

## 中文题目

给你一个整数数组 `groups`，其中 `groups[i]` 表示第 `i` 组的大小。另给你一个整数数组 `elements`。

请你根据以下规则为每个组分配 **一个** 元素：

- 如果 `groups[i]` 能被 `elements[j]` 整除，则下标为 `j` 的元素可以分配给组 `i`。
- 如果有多个元素满足条件，则分配 **最小的下标** `j` 的元素。
- 如果没有元素满足条件，则分配 -1 。

返回一个整数数组 `assigned`，其中 `assigned[i]` 是分配给组 `i` 的元素的索引，若无合适的元素，则为 -1。

**注意：**一个元素可以分配给多个组。

**示例 1：**

**输入：** groups = \[8,4,3,2,4\], elements = \[4,2\]

**输出：** \[0,0,-1,1,0\]

**解释：**

- `elements[0] = 4` 被分配给组 0、1 和 4。
- `elements[1] = 2` 被分配给组 3。
- 无法为组 2 分配任何元素，分配 -1 。

**示例 2：**

**输入：** groups = \[2,3,5,7\], elements = \[5,3,3\]

**输出：** \[-1,1,0,-1\]

**解释：**

- `elements[1] = 3` 被分配给组 1。
- `elements[0] = 5` 被分配给组 2。
- 无法为组 0 和组 3 分配任何元素，分配 -1 。

**示例 3：**

**输入：** groups = \[10,21,30,41\], elements = \[2,1\]

**输出：** \[0,1,0,1\]

**解释：**

`elements[0] = 2` 被分配给所有偶数值的组，而 `elements[1] = 1` 被分配给所有奇数值的组。

**提示：**

- `1 <= groups.length <= 105`
- `1 <= elements.length <= 105`
- `1 <= groups[i] <= 105`
- `1 <= elements[i] <= 105`

## English Statement

You are given an integer array `groups`, where `groups[i]` represents the size of the `ith` group. You are also given an integer array `elements`.

Your task is to assign **one** element to each group based on the following rules:

- An element at index `j` can be assigned to a group `i` if `groups[i]` is **divisible** by `elements[j]`.
- If there are multiple elements that can be assigned, assign the element with the **smallest index** `j`.
- If no element satisfies the condition for a group, assign -1 to that group.

Return an integer array `assigned`, where `assigned[i]` is the index of the element chosen for group `i`, or -1 if no suitable element exists.

**Note**: An element may be assigned to more than one group.

**Example 1:**

**Input:** groups = \[8,4,3,2,4\], elements = \[4,2\]

**Output:** \[0,0,-1,1,0\]

**Explanation:**

- `elements[0] = 4` is assigned to groups 0, 1, and 4.
- `elements[1] = 2` is assigned to group 3.
- Group 2 cannot be assigned any element.

**Example 2:**

**Input:** groups = \[2,3,5,7\], elements = \[5,3,3\]

**Output:** \[-1,1,0,-1\]

**Explanation:**

- `elements[1] = 3` is assigned to group 1.
- `elements[0] = 5` is assigned to group 2.
- Groups 0 and 3 cannot be assigned any element.

**Example 3:**

**Input:** groups = \[10,21,30,41\], elements = \[2,1\]

**Output:** \[0,1,0,1\]

**Explanation:**

`elements[0] = 2` is assigned to the groups with even values, and `elements[1] = 1` is assigned to the groups with odd values.

**Constraints:**

- `1 <= groups.length <= 105`
- `1 <= elements.length <= 105`
- `1 <= groups[i] <= 105`
- `1 <= elements[i] <= 105`

## Hints

- Can a sieve-like approach be applied here?
- Starting from the smallest index, iterate through the multiples of the element and assign it to groups divisible by that value.
- Process each element once.
- Find all divisors of each group, then match them with elements.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def assignElements(self, groups: List[int], elements: List[int]) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> assignElements(vector<int>& groups, vector<int>& elements) {
        
    }
};
```
