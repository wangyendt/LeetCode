---
id: "3531"
slug: "count-covered-buildings"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","hash-table","sorting"]
ac_rate: 62.01927036152516
likes: 33
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-covered-buildings/"
leetcode_com_url: "https://leetcode.com/problems/count-covered-buildings/"
---

# 3531. 统计被覆盖的建筑 / Count Covered Buildings

## 中文题目

给你一个正整数 `n`，表示一个 `n x n` 的城市，同时给定一个二维数组 `buildings`，其中 `buildings[i] = [x, y]` 表示位于坐标 `[x, y]` 的一个 **唯一** 建筑。

如果一个建筑在四个方向（左、右、上、下）中每个方向上都至少存在一个建筑，则称该建筑 **被覆盖** 。

返回 **被覆盖** 的建筑数量。

**示例 1：**

![](https://pic.leetcode.cn/1745660407-qtNUjI-telegram-cloud-photo-size-5-6212982906394101085-m.jpg)

**输入:** n = 3, buildings = \[\[1,2\],\[2,2\],\[3,2\],\[2,1\],\[2,3\]\]

**输出:** 1

**解释:**

- 只有建筑 `[2,2]` 被覆盖，因为它在每个方向上都至少存在一个建筑：

  - 上方 (`[1,2]`)
  - 下方 (`[3,2]`)
  - 左方 (`[2,1]`)
  - 右方 (`[2,3]`)
- 因此，被覆盖的建筑数量是 1。

**示例 2：**

![](https://pic.leetcode.cn/1745660407-tUMUKl-telegram-cloud-photo-size-5-6212982906394101086-m.jpg)

**输入:** n = 3, buildings = \[\[1,1\],\[1,2\],\[2,1\],\[2,2\]\]

**输出:** 0

**解释:**

- 没有任何一个建筑在每个方向上都有至少一个建筑。

**示例 3：**

![](https://pic.leetcode.cn/1745660407-bQIwBX-telegram-cloud-photo-size-5-6248862251436067566-x.jpg)

**输入:** n = 5, buildings = \[\[1,3\],\[3,2\],\[3,3\],\[3,5\],\[5,3\]\]

**输出:** 1

**解释:**

- 只有建筑 `[3,3]` 被覆盖，因为它在每个方向上至少存在一个建筑：

  - 上方 (`[1,3]`)
  - 下方 (`[5,3]`)
  - 左方 (`[3,2]`)
  - 右方 (`[3,5]`)
- 因此，被覆盖的建筑数量是 1。

**提示：**

- `2 <= n <= 105`
- `1 <= buildings.length <= 105`
- `buildings[i] = [x, y]`
- `1 <= x, y <= n`
- `buildings` 中所有坐标均 **唯一** 。

## English Statement

You are given a positive integer `n`, representing an `n x n` city. You are also given a 2D grid `buildings`, where `buildings[i] = [x, y]` denotes a **unique** building located at coordinates `[x, y]`.

A building is **covered** if there is at least one building in all **four** directions: left, right, above, and below.

Return the number of **covered** buildings.

**Example 1:**

![](https://assets.leetcode.com/uploads/2025/03/04/telegram-cloud-photo-size-5-6212982906394101085-m.jpg)

**Input:** n = 3, buildings = \[\[1,2\],\[2,2\],\[3,2\],\[2,1\],\[2,3\]\]

**Output:** 1

**Explanation:**

- Only building `[2,2]` is covered as it has at least one building:

  - above (`[1,2]`)
  - below (`[3,2]`)
  - left (`[2,1]`)
  - right (`[2,3]`)
- Thus, the count of covered buildings is 1.

**Example 2:**

![](https://assets.leetcode.com/uploads/2025/03/04/telegram-cloud-photo-size-5-6212982906394101086-m.jpg)

**Input:** n = 3, buildings = \[\[1,1\],\[1,2\],\[2,1\],\[2,2\]\]

**Output:** 0

**Explanation:**

- No building has at least one building in all four directions.

**Example 3:**

![](https://assets.leetcode.com/uploads/2025/03/16/telegram-cloud-photo-size-5-6248862251436067566-x.jpg)

**Input:** n = 5, buildings = \[\[1,3\],\[3,2\],\[3,3\],\[3,5\],\[5,3\]\]

**Output:** 1

**Explanation:**

- Only building `[3,3]` is covered as it has at least one building:

  - above (`[1,3]`)
  - below (`[5,3]`)
  - left (`[3,2]`)
  - right (`[3,5]`)
- Thus, the count of covered buildings is 1.

**Constraints:**

- `2 <= n <= 105`
- ` 1 <= buildings.length <= 105  `
- `buildings[i] = [x, y]`
- `1 <= x, y <= n`
- All coordinates of `buildings` are **unique**.

## Hints

- Group buildings with the same x or y value together, and sort each group.
- In each sorted list, the buildings that are not at the first or last positions are covered in that direction.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def countCoveredBuildings(self, n: int, buildings: List[List[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int countCoveredBuildings(int n, vector<vector<int>>& buildings) {
        
    }
};
```
