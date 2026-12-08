---
id: "3516"
slug: "find-closest-person"
difficulty: "Easy"
category: "Algorithms"
tags: ["math"]
ac_rate: 87.36296451963153
likes: 21
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-closest-person/"
leetcode_com_url: "https://leetcode.com/problems/find-closest-person/"
---

# 3516. 找到最近的人 / Find Closest Person

## 中文题目

给你三个整数 `x`、`y` 和 `z`，表示数轴上三个人的位置：

- `x` 是第 1 个人的位置。
- `y` 是第 2 个人的位置。
- `z` 是第 3 个人的位置，第 3 个人 **不会移动** 。

第 1 个人和第 2 个人以 **相同** 的速度向第 3 个人移动。

判断谁会 **先** 到达第 3 个人的位置：

- 如果第 1 个人先到达，返回 1 。
- 如果第 2 个人先到达，返回 2 。
- 如果两个人同时到达，返回 **0** 。

根据上述规则返回结果。

**示例 1：**

**输入：** x = 2, y = 7, z = 4

**输出：** 1

**解释：**

- 第 1 个人在位置 2，到达第 3 个人（位置 4）需要 2 步。
- 第 2 个人在位置 7，到达第 3 个人需要 3 步。

由于第 1 个人先到达，所以输出为 1。

**示例 2：**

**输入：** x = 2, y = 5, z = 6

**输出：** 2

**解释：**

- 第 1 个人在位置 2，到达第 3 个人（位置 6）需要 4 步。
- 第 2 个人在位置 5，到达第 3 个人需要 1 步。

由于第 2 个人先到达，所以输出为 2。

**示例 3：**

**输入：** x = 1, y = 5, z = 3

**输出：** 0

**解释：**

- 第 1 个人在位置 1，到达第 3 个人（位置 3）需要 2 步。
- 第 2 个人在位置 5，到达第 3 个人需要 2 步。

由于两个人同时到达，所以输出为 0。

**提示：**

- `1 <= x, y, z <= 100`

## English Statement

You are given three integers `x`, `y`, and `z`, representing the positions of three people on a number line:

- `x` is the position of Person 1.
- `y` is the position of Person 2.
- `z` is the position of Person 3, who does **not** move.

Both Person 1 and Person 2 move toward Person 3 at the **same** speed.

Determine which person reaches Person 3 **first**:

- Return 1 if Person 1 arrives first.
- Return 2 if Person 2 arrives first.
- Return 0 if both arrive at the **same** time.

Return the result accordingly.

**Example 1:**

**Input:** x = 2, y = 7, z = 4

**Output:** 1

**Explanation:**

- Person 1 is at position 2 and can reach Person 3 (at position 4) in 2 steps.
- Person 2 is at position 7 and can reach Person 3 in 3 steps.

Since Person 1 reaches Person 3 first, the output is 1.

**Example 2:**

**Input:** x = 2, y = 5, z = 6

**Output:** 2

**Explanation:**

- Person 1 is at position 2 and can reach Person 3 (at position 6) in 4 steps.
- Person 2 is at position 5 and can reach Person 3 in 1 step.

Since Person 2 reaches Person 3 first, the output is 2.

**Example 3:**

**Input:** x = 1, y = 5, z = 3

**Output:** 0

**Explanation:**

- Person 1 is at position 1 and can reach Person 3 (at position 3) in 2 steps.
- Person 2 is at position 5 and can reach Person 3 in 2 steps.

Since both Person 1 and Person 2 reach Person 3 at the same time, the output is 0.

**Constraints:**

- `1 <= x, y, z <= 100`

## Hints

- Compare the distances from Persons 1 and 2 to Person 3 to determine the answer.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def findClosest(self, x: int, y: int, z: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int findClosest(int x, int y, int z) {
        
    }
};
```
