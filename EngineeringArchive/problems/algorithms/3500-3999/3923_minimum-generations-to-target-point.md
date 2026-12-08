---
id: "3923"
slug: "minimum-generations-to-target-point"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","hash-table","simulation"]
ac_rate: 49.68999114260407
likes: 4
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-generations-to-target-point/"
leetcode_com_url: "https://leetcode.com/problems/minimum-generations-to-target-point/"
---

# 3923. 得到目标点的最少代数 / Minimum Generations to Target Point

## 中文题目

给你一个二维整数数组 `points` ，其中 `points[i] = [xi, yi, zi]` 表示三维空间中的一个点，以及一个表示目标点的整数数组 `target` 。

定义 **第 0 代** 为初始点列表。对于每个整数 `k >= 1`，按如下方式形成第 `k` 代：

- 考虑从第 0 代到第 `k - 1` 代产生的所有点中提取的每一对两个 **不同的** 点 `a = [x1, y1, z1]` 和 `b = [x2, y2, z2]`。
- 对于每一对这样的点，计算 `c = [floor((x1 + x2) / 2), floor((y1 + y2) / 2), floor((z1 + z2) / 2)]` 并将每一个这样的 `c` 收集到第 `k` 代中。
- 第 `k` 代中的所有点都是由第 0 代到第 `k - 1` 代中的点 **同时** 产生的。
- 在第 `k` 代形成之后，第 `k` 代中的点将被视为可用于形成后代。

返回使 `target` 出现在第 0 代到第 `k` 代之中的 **最小** 整数 `k`。如果 `target` 已经在初始点中，则返回 0。如果无法获得 `target`，则返回 -1。

注意：

- **floor** 表示向 **下** 取整到最接近的整数。
- “两个 **不同的** 点”意味着选择的两个点必须具有 **不同的** `(x, y, z)` 坐标。一个点不能与自身配对，并且具有 **完全相同** 坐标的两个点也不可以配对。

**示例 1：**

**输入：** points = \[\[0,0,0\],\[6,6,6\]\], target = \[3,3,3\]

**输出：** 1

**解释：**

- **第 0 代：** 初始 `points = [[0, 0, 0], [6, 6, 6]]`。
- `target = [3, 3, 3]` 不存在于第 0 代中。
- **第 1 代：** 对于第 0 代中的每一对点，我们创建新的点。

  - 使用 `[0, 0, 0]` 和 `[6, 6, 6]`，我们生成 `[3, 3, 3]`。
- 第 1 代之后，`points = [[0, 0, 0], [6, 6, 6], [3, 3, 3]]`。
- `target = [3, 3, 3]` 在第 1 代中被找到，因此最小的 `k` 为 1。

**示例 2：**

**输入：** points = \[\[0,0,0\],\[5,5,5\]\], target = \[1,1,1\]

**输出：** 2

**解释：**

- **第 0 代：** 初始 `points = [[0, 0, 0], [5, 5, 5]]`。
- `target = [1, 1, 1]` 不存在于第 0 代中。
- **第 1 代：** 对于第 0 代中的每一对点，我们创建新的点。

  - 使用 `[0, 0, 0]` 和 `[5, 5, 5]`，我们生成 `[2, 2, 2]`。
- 第 1 代之后，`points = [[0, 0, 0], [5, 5, 5], [2, 2, 2]]`。
- **第 2 代：** 对于第 1 代之后可用的每一对点，我们创建新的点。

  - 使用 `[0, 0, 0]` 和 `[5, 5, 5]`，我们生成 `[2, 2, 2]`。
  - 使用 `[0, 0, 0]` 和 `[2, 2, 2]`，我们生成 `[1, 1, 1]`。
  - 使用 `[5, 5, 5]` 和 `[2, 2, 2]`，我们生成 `[3, 3, 3]`。
- 第 2 代之后，`points = [[0, 0, 0], [5, 5, 5], [2, 2, 2], [1, 1, 1], [3, 3, 3]]`。
- `target = [1, 1, 1]` 在第 2 代中被找到，因此最小的 `k` 为 2。

**示例 3：**

**输入：** points = \[\[0,0,0\],\[2,2,2\],\[3,3,3\]\], target = \[2,2,2\]

**输出：** 0

**解释：**

- **第 0 代：** 初始 `points = [[0, 0, 0], [2, 2, 2], [3, 3, 3]]`。
- `target = [2, 2, 2]` 已经存在于第 0 代中，因此最小的 `k` 为 0。

**示例 4：**

**输入：** points = \[\[1,2,3\]\], target = \[5,5,5\]

**输出：** -1

**解释：**

- 只有一个初始点可用，因此无法生成新点。
- 因此，无法获得目标，答案为 -1。

**提示：**

- `1 <= points.length <= 20`
- `points[i] = [xi, yi, zi]`
- `0 <= xi, yi, zi <= 6`
- `target.length == 3`
- `​​​​​​​0 <= target[i] <= 6`
- 初始点集合不包含重复项。

## English Statement

You are given a 2D integer array `points` where `points[i] = [xi, yi, zi]` represents a point in 3D space, and an integer array `target` representing a target point.

Define **generation** 0 as the initial list of points. For each integer `k >= 1`, form generation `k` as follows:

- Consider every pair of two **distinct** points `a = [x1, y1, z1]` and `b = [x2, y2, z2]` taken from all points produced in generations 0 through `k - 1`.
- For each such pair, compute `c = [floor((x1 + x2) / 2), floor((y1 + y2) / 2), floor((z1 + z2) / 2)]` and collect every such `c` into a generation `k`.
- All points in the generation `k` are produced **simultaneously** from points in generations 0 through​​​​​​​ `k - 1`.
- After generation `k` is formed, the points in the generation `k` are considered available for forming later generations.

Return the **smallest** integer `k` such that the `target` appears in one of the generations 0 through `k`. If the `target` is already in the initial points, return 0. If it is impossible to obtain the `target`, return -1.

Notes:

- **floor** denotes rounding **down** to the nearest integer.
- "Two **distinct** points" means the two chosen points must have **different** `(x, y, z)` coordinates. A point cannot be paired with itself, and pairing two points with **identical** coordinates is not possible.

**Example 1:**

**Input:** points = \[\[0,0,0\],\[6,6,6\]\], target = \[3,3,3\]

**Output:** 1

**Explanation:**

- **Generation 0:** The initial `points = [[0, 0, 0], [6, 6, 6]]`.
- The `target = [3, 3, 3]` does not exist in generation 0.
- **Generation 1:** For each pair of points in generation 0, we create new points.

  - Using `[0, 0, 0]` and `[6, 6, 6]`, we generate `[3, 3, 3]`.
- After generation 1, `points = [[0, 0, 0], [6, 6, 6], [3, 3, 3]]`.
- The `target = [3, 3, 3]` is found in generation 1, so the smallest `k` is 1.

**Example 2:**

**Input:** points = \[\[0,0,0\],\[5,5,5\]\], target = \[1,1,1\]

**Output:** 2

**Explanation:**

- **Generation 0:** The initial `points = [[0, 0, 0], [5, 5, 5]]`.
- The `target = [1, 1, 1]` does not exist in generation 0.
- **Generation 1:** For each pair of points in generation 0, we create new points.

  - Using `[0, 0, 0]` and `[5, 5, 5]`, we generate `[2, 2, 2]`.
- After generation 1, `points = [[0, 0, 0], [5, 5, 5], [2, 2, 2]]`.
- **Generation 2:** For each pair of points available after generation 1, we create new points.

  - Using `[0, 0, 0]` and `[5, 5, 5]`, we generate `[2, 2, 2]`.
  - Using `[0, 0, 0]` and `[2, 2, 2]`, we generate `[1, 1, 1]`.
  - Using `[5, 5, 5]` and `[2, 2, 2]`, we generate `[3, 3, 3]`.
- After generation 2, `points = [[0, 0, 0], [5, 5, 5], [2, 2, 2], [1, 1, 1], [3, 3, 3]]`.
- The `target = [1, 1, 1]` is found in generation 2, so the smallest `k` is 2.

**Example 3:**

**Input:** points = \[\[0,0,0\],\[2,2,2\],\[3,3,3\]\], target = \[2,2,2\]

**Output:** 0

**Explanation:**

- **Generation 0:** The initial `points = [[0, 0, 0], [2, 2, 2], [3, 3, 3]]`.
- The `target = [2, 2, 2]` already exists in generation 0, so the smallest `k` is 0.

**Example 4:**

**Input:** points = \[\[1,2,3\]\], target = \[5,5,5\]

**Output:** -1

**Explanation:**

- Only one initial point is available, so no new points can be generated.
- Therefore, the target cannot be obtained, and the answer is -1.

**Constraints:**

- `1 <= points.length <= 20`
- `points[i] = [xi, yi, zi​​​​​​​]`
- `0 <= xi, yi, zi <= 6`
- `target.length == 3`
- `​​​​​​​0 <= target[i] <= 6`
- The initial set of points contains no duplicates.

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minGenerations(self, points: List[List[int]], target: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minGenerations(vector<vector<int>>& points, vector<int>& target) {
        
    }
};
```
