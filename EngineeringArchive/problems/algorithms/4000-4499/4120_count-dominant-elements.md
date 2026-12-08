---
id: "4120"
slug: "count-dominant-elements"
difficulty: "Easy"
category: "Algorithms"
tags: []
ac_rate: 58.87743413516609
likes: 1
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-dominant-elements/"
leetcode_com_url: "https://leetcode.com/problems/count-dominant-elements/"
---

# 4120. 统计优势元素的数量 / Count Dominant Elements

## 中文题目

给你一个整数数组 `nums`。

如果 `nums` 中的某个元素 **大于或等于** 其相邻元素的平均值，则称它为 **优势** 元素。

`nums[i]` 的相邻元素是 `nums[i - 1]` 和 `nums[i + 1]`，仅在对应下标存在时计入。

没有相邻元素的单个元素视为 **优势** 元素。

返回 `nums` 中 **优势** 元素的数量。

**示例 1：**

**输入：** nums = \[1,10,2\]

**输出：** 1

**解释：**

- 对于 `nums[0] = 1`，它唯一的相邻元素是 10。由于 `1 < 10`，它不是优势元素。
- 对于 `nums[1] = 10`，它的相邻元素是 1 和 2，平均值为 `(1 + 2) / 2 = 1.5`。由于 `10 > 1.5`，它是优势元素。
- 对于 `nums[2] = 2`，它唯一的相邻元素是 10。由于 `2 < 10`，它不是优势元素。

因此，答案是 1。

**示例 2：**

**输入：** nums = \[6,4,2\]

**输出：** 2

**解释：**

- 对于 `nums[0] = 6`，它唯一的相邻元素是 4。由于 `6 > 4`，它是优势元素。
- 对于 `nums[1] = 4`，它的相邻元素是 6 和 2，平均值为 `(6 + 2) / 2 = 4`。由于 `4 = 4`，它是优势元素。
- 对于 `nums[2] = 2`，它唯一的相邻元素是 4。由于 `2 < 4`，它不是优势元素。

因此，答案是 2。

**示例 3：**

**输入：** nums = \[7\]

**输出：** 1

**解释：**

- 对于 `nums[0] = 7`，它没有相邻元素，因此它是优势元素。

因此，答案是 1。

**提示：**

- `1 <= nums.length <= 100`
- `1 <= nums[i] <= 100`

## English Statement

You are given an integer array `nums`.

An element in `nums` is called **dominant** if it is **greater than or equal to** the average of its immediate neighbors.

The immediate neighbors of `nums[i]` are `nums[i - 1]` and `nums[i + 1]`, when those indices exist.

A single element with no neighbors is considered **dominant**.

Return the number of **dominant** elements in `nums`.

**Example 1:**

**Input:** nums = \[1,10,2\]

**Output:** 1

**Explanation:**

- For `nums[0] = 1`, its only neighbor is 10. Since `1 < 10`, it is not dominant.
- For `nums[1] = 10`, its neighbors are 1 and 2. Their average is `(1 + 2) / 2 = 1.5`. Since `10 > 1.5`, it is dominant.
- For `nums[2] = 2`, its only neighbor is 10. Since `2 < 10`, it is not dominant.

Therefore, the answer is 1.

**Example 2:**

**Input:** nums = \[6,4,2\]

**Output:** 2

**Explanation:**

- For `nums[0] = 6`, its only neighbor is 4. Since `6 > 4`, it is dominant.
- For `nums[1] = 4`, its neighbors are 6 and 2. Their average is `(6 + 2) / 2 = 4`. Since `4 = 4`, it is dominant.
- For `nums[2] = 2`, its only neighbor is 4. Since `2 < 4`, it is not dominant.

Therefore, the answer is 2.

**Example 3:**

**Input:** nums = \[7\]

**Output:** 1

**Explanation:**

- For `nums[0] = 7`, it has no neighbors, so it is dominant.

Therefore, the answer is 1.

**Constraints:**

- `1 <= nums.length <= 100`
- `1 <= nums[i] <= 100`

## Hints

- Check each element independently using only its existing immediate neighbors.
- Let `sum` be the sum of those neighbors and `count` their number. Avoid division by checking whether `nums[i] * count >= sum`.
- If there are no neighbors, the element is dominant. Count all elements that satisfy the condition.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def countDominantElements(self, nums: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int countDominantElements(vector<int>& nums) {
        
    }
};
```
