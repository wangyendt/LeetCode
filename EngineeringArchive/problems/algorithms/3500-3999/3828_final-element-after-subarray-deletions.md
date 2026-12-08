---
id: "3828"
slug: "final-element-after-subarray-deletions"
difficulty: "Medium"
category: "Algorithms"
tags: ["brainteaser","array","math","game-theory"]
ac_rate: 58.203414996288046
likes: 8
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/final-element-after-subarray-deletions/"
leetcode_com_url: "https://leetcode.com/problems/final-element-after-subarray-deletions/"
---

# 3828. 删除子数组后的最终元素 / Final Element After Subarray Deletions

## 中文题目

给你一个整数数组 `nums`。

有两名玩家，Alice 和 Bob，轮流进行游戏，Alice 先手。

- 在每一轮中，当前玩家可以选择任意一个**子数组** `nums[l..r]`，满足 `r - l + 1 < m`，其中 `m` 是 **当前数组的长度**。
- 被选中的 **子数组将被移除**，剩余的元素将**连接** 起来形成新的数组。
- 游戏持续进行，直到 **仅剩一个** 元素为止。

Alice 的目标是 **最大化** 最终剩下的元素，而 Bob 的目标则是 **最小化** 它。假设双方都采取最优策略，返回最终剩下的元素的值。

**子数组** 是数组中连续的且 **非空** 的一段元素。

**示例 1：**

**输入：** nums = \[1,5,2\]

**输出：** 2

**解释：**

一种有效的最优策略：

- Alice 移除`[1]`，数组变为`[5, 2]`。
- Bob 移除`[5]`，数组变为`[2]`。因此，答案是 2。

**示例 2：**

**输入：** nums = \[3,7\]

**输出：** 7

**解释：**

Alice 移除`[3]`，数组变为`[7]`。由于 Bob 无法再进行回合，答案是 7。

**提示：**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 105`

## English Statement

You are given an integer array `nums`.

Two players, Alice and Bob, play a game in turns, with Alice playing first.

- In each turn, the current player chooses any **subarray** `nums[l..r]` such that `r - l + 1 < m`, where `m` is the **current length** of the array.
- The selected **subarray is removed**, and the remaining elements are **concatenated** to form the new array.
- The game continues until **only one** element remains.

Alice aims to **maximize** the final element, while Bob aims to **minimize** it. Assuming both play optimally, return the value of the final remaining element.

**Example 1:**

**Input:** nums = \[1,5,2\]

**Output:** 2

**Explanation:**

One valid optimal strategy:

- Alice removes `[1]`, array becomes `[5, 2]`.
- Bob removes `[5]`, array becomes `[2]`​​​​​​​. Thus, the answer is 2.

**Example 2:**

**Input:** nums = \[3,7\]

**Output:** 7

**Explanation:**

Alice removes `[3]`, leaving the array `[7]`. Since Bob cannot play a turn now, the answer is 7.

**Constraints:**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 105`

## Hints

- Observe which positions Alice can force to survive her first move so that Bob cannot remove them afterward.
- Any middle element can always be removed by Bob, so only the endpoints can be protected.
- Alice chooses the better endpoint: the answer is `max(nums[0], nums[len(nums) - 1])`.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def finalElement(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int finalElement(vector<int>& nums) {
        
    }
};
```
