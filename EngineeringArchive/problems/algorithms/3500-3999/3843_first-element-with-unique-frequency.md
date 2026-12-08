---
id: "3843"
slug: "first-element-with-unique-frequency"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","hash-table","counting"]
ac_rate: 57.03105276445342
likes: 4
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/first-element-with-unique-frequency/"
leetcode_com_url: "https://leetcode.com/problems/first-element-with-unique-frequency/"
---

# 3843. 频率唯一的第一个元素 / First Element with Unique Frequency

## 中文题目

给你一个整数数组 `nums`。

返回数组中第一个（从左到右扫描）**出现频率与众不同** 的元素。如果不存在这样的元素，返回 -1。

**示例 1：**

**输入：** nums = \[20,10,30,30\]

**输出：** 30

**解释：**

- 20 出现了 1 次。
- 10 出现了 1 次。
- 30 出现了 2 次。
- 30 的出现频率是唯一的，因为没有其他整数恰好出现 2 次。

**示例 2：**

**输入：** nums = \[20,20,10,30,30,30\]

**输出：** 20

**解释：**

- 20 出现了 2 次。
- 10 出现了 1 次。
- 30 出现了 3 次。
- 20、10 和 30 的出现频率各不相同。第一个出现频率唯一的元素是 20。

**示例 3：**

**输入：** nums = \[10,10,20,20\]

**输出：** -1

**解释：**

- 10 出现了 2 次。
- 20 出现了 2 次。
- 没有任何元素的出现频率是唯一的。

**提示：**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 105`

## English Statement

You are given an integer array `nums`.

Return an integer denoting the **first** element (scanning from left to right) in `nums` whose **frequency** is **unique**. That is, no other integer appears the same number of times in `nums`. If there is no such element, return -1.

**Example 1:**

**Input:** nums = \[20,10,30,30\]

**Output:** 30

**Explanation:**

- 20 appears once.
- 10 appears once.
- 30 appears twice.
- The frequency of 30 is unique because no other integer appears exactly twice.

**Example 2:**

**Input:** nums = \[20,20,10,30,30,30\]

**Output:** 20

**Explanation:**

- 20 appears twice.
- 10 appears once.
- 30 appears 3 times.
- The frequency of 20, 10, and 30 are unique. The first element that has unique frequency is 20.

**Example 3:**

**Input:** nums = \[10,10,20,20\]

**Output:** -1

**Explanation:**

- 10 appears twice.
- 20 appears twice.
- No element has a unique frequency.

**Constraints:**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 105`

## Hints

- Use two hash maps: one `freq` and one `freqCount`
- First pass: for each `x` in `nums` do `freq[x] += 1`
- Build counts of frequencies: for each `f` in values of `freq` do `freqCount[f] += 1`
- Scan `nums` from left to right and return the first `x` with `freqCount[freq[x]] == 1`; return `-1` if none

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def firstUniqueFreq(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int firstUniqueFreq(vector<int>& nums) {
        
    }
};
```
