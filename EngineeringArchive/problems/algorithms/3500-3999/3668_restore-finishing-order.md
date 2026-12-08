---
id: "3668"
slug: "restore-finishing-order"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","hash-table"]
ac_rate: 87.48221906116643
likes: 3
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/restore-finishing-order/"
leetcode_com_url: "https://leetcode.com/problems/restore-finishing-order/"
---

# 3668. 重排完成顺序 / Restore Finishing Order

## 中文题目

给你一个长度为 `n` 的整数数组 `order` 和一个整数数组 `friends`。

- `order` 包含从 1 到 `n` 的每个整数，且 **恰好出现一次** ，表示比赛中参赛者按照 **完成顺序** 的 ID。
- `friends` 包含你朋友们的 ID，按照 **严格递增** 的顺序排列。`friends` 中的每个 ID 都保证出现在 `order` 数组中。

请返回一个数组，包含你朋友们的 ID，按照他们的 **完成顺序** 排列。

**示例 1：**

**输入：**order = \[3,1,2,5,4\], friends = \[1,3,4\]

**输出：**\[3,1,4\]

**解释：**

完成顺序是 `[3, 1, 2, 5, 4]`。因此，你朋友的完成顺序是 `[3, 1, 4]`。

**示例 2：**

**输入：**order = \[1,4,5,3,2\], friends = \[2,5\]

**输出：**\[5,2\]

**解释：**

完成顺序是 `[1, 4, 5, 3, 2]`。因此，你朋友的完成顺序是 `[5, 2]`。

**提示：**

- `1 <= n == order.length <= 100`
- `order` 包含从 1 到 `n` 的每个整数，且恰好出现一次
- `1 <= friends.length <= min(8, n)`
- `1 <= friends[i] <= n`
- `friends` 是严格递增的

## English Statement

You are given an integer array `order` of length `n` and an integer array `friends`.

- `order` contains every integer from 1 to `n` **exactly once**, representing the IDs of the participants of a race in their **finishing** order.
- `friends` contains the IDs of your friends in the race **sorted** in strictly increasing order. Each ID in friends is guaranteed to appear in the `order` array.

Return an array containing your friends' IDs in their **finishing** order.

**Example 1:**

**Input:** order = \[3,1,2,5,4\], friends = \[1,3,4\]

**Output:** \[3,1,4\]

**Explanation:**

The finishing order is `[3, 1, 2, 5, 4]`. Therefore, the finishing order of your friends is `[3, 1, 4]`.

**Example 2:**

**Input:** order = \[1,4,5,3,2\], friends = \[2,5\]

**Output:** \[5,2\]

**Explanation:**

The finishing order is `[1, 4, 5, 3, 2]`. Therefore, the finishing order of your friends is `[5, 2]`.

**Constraints:**

- `1 <= n == order.length <= 100`
- `order` contains every integer from 1 to `n` exactly once
- `1 <= friends.length <= min(8, n)`
- `1 <= friends[i] <= n`
- `friends` is strictly increasing

## Hints

- Use a hash set for quick friend lookups from `friends`.
- Iterate over `order`, checking the set to collect your friends in finishing order.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def recoverOrder(self, order: List[int], friends: List[int]) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> recoverOrder(vector<int>& order, vector<int>& friends) {
        
    }
};
```
