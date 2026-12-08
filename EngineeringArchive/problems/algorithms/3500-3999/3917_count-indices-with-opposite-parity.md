---
id: "3917"
slug: "count-indices-with-opposite-parity"
difficulty: "Easy"
category: "Algorithms"
tags: ["array"]
ac_rate: 85.16080020258293
likes: 4
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-indices-with-opposite-parity/"
leetcode_com_url: "https://leetcode.com/problems/count-indices-with-opposite-parity/"
---

# 3917. 统计下标的相反奇偶性得分 / Count Indices With Opposite Parity

## 中文题目

给你一个长度为 `n` 的整数数组 `nums`。

下标 `i` 的 **分数** 定义为满足以下条件的下标 `j` 的数量：

- `i < j < n`，并且
- `nums[i]` 和 `nums[j]` 的奇偶性不同（一个为偶数，另一个为奇数）。

返回一个长度为 `n` 的整数数组 `answer`，其中 `answer[i]` 表示下标 `i` 的分数。

**示例 1：**

**输入：** nums = \[1,2,3,4\]

**输出：** \[2,1,1,0\]

**解释：**

- `nums[0] = 1`，为奇数。因此，下标 `j = 1` 和 `j = 3` 满足条件，所以下标 0 的分数为 2。
- `nums[1] = 2`，为偶数。因此，下标 `j = 2` 满足条件，所以下标 1 的分数为 1。
- `nums[2] = 3`，为奇数。因此，下标 `j = 3` 满足条件，所以下标 2 的分数为 1。
- `nums[3] = 4`，为偶数。因此，没有下标满足条件，所以下标 3 的分数为 0。

因此，`answer = [2, 1, 1, 0]`。

**示例 2：**

**输入：** nums = \[1\]

**输出：** \[0\]

**解释：**

`nums` 中只有一个元素。因此，下标 0 的分数为 0。

**提示：**

- `1 <= nums.length <= 100`
- `1 <= nums[i] <= 100`

## English Statement

You are given an integer array `nums` of length `n`.

The **score** of an index `i` is defined as the number of indices `j` such that:

- `i < j < n`, and
- `nums[i]` and `nums[j]` have different parity (one is even and the other is odd).

Return an integer array `answer` of length `n`, where `answer[i]` is the score of index `i`.

**Example 1:**

**Input:** nums = \[1,2,3,4\]

**Output:** \[2,1,1,0\]

**Explanation:**

- `nums[0] = 1`, which is odd. Thus, the indices `j = 1` and `j = 3` satisfy the conditions, so the score of index 0 is 2.
- `nums[1] = 2`, which is even. Thus, the index `j = 2` satisfies the conditions, so the score of index 1 is 1.
- `nums[2] = 3`, which is odd. Thus, the index `j = 3` satisfies the conditions, so the score of index 2 is 1.
- `nums[3] = 4`, which is even. Thus, no index satisfies the conditions, so the score of index 3 is 0.

Thus, the `answer = [2, 1, 1, 0]`.

**Example 2:**

**Input:** nums = \[1\]

**Output:** \[0\]

**Explanation:**

There is only one element in `nums`. Thus, the score of index 0 is 0.

**Constraints:**

- `1 <= nums.length <= 100`
- `1 <= nums[i] <= 100`

## Hints

- Naive bruteforce works

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def countOppositeParity(self, nums: list[int]) -> list[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> countOppositeParity(vector<int>& nums) {
        
    }
};
```
