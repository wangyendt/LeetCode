---
id: "881"
slug: "boats-to-save-people"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","array","two-pointers","sorting","timsort"]
ac_rate: 58.18505808512101
likes: 394
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/boats-to-save-people/"
leetcode_com_url: "https://leetcode.com/problems/boats-to-save-people/"
---

# 881. 救生艇 / Boats to Save People

## 中文题目

给定数组 `people` 。`people[i]`表示第 `i`<sup> </sup>个人的体重 ，**船的数量不限**，每艘船可以承载的最大重量为 `limit`。

每艘船最多可同时载两人，但条件是这些人的重量之和最多为 `limit`。

返回 *承载所有人所需的最小船数* 。

**示例 1：**

```
输入：people = [1,2], limit = 3
输出：1
解释：1 艘船载 (1, 2)
```

**示例 2：**

```
输入：people = [3,2,2,1], limit = 3
输出：3
解释：3 艘船分别载 (1, 2), (2) 和 (3)
```

**示例 3：**

```
输入：people = [3,5,3,4], limit = 5
输出：4
解释：4 艘船分别载 (3), (3), (4), (5)
```

**提示：**

- `1 <= people.length <= 5 * 104`
- `1 <= people[i] <= limit <= 3 * 104`

## English Statement

You are given an array `people` where `people[i]` is the weight of the `ith` person, and an **infinite number of boats** where each boat can carry a maximum weight of `limit`. Each boat carries at most two people at the same time, provided the sum of the weight of those people is at most `limit`.

Return *the minimum number of boats to carry every given person*.

**Example 1:**

```
Input: people = [1,2], limit = 3
Output: 1
Explanation: 1 boat (1, 2)
```

**Example 2:**

```
Input: people = [3,2,2,1], limit = 3
Output: 3
Explanation: 3 boats (1, 2), (2) and (3)
```

**Example 3:**

```
Input: people = [3,5,3,4], limit = 5
Output: 4
Explanation: 4 boats (3), (3), (4), (5)
```

**Constraints:**

- `1 <= people.length <= 5 * 104`
- `1 <= people[i] <= limit <= 3 * 104`

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def numRescueBoats(self, people: list[int], limit: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int numRescueBoats(vector<int>& people, int limit) {
        
    }
};
```
