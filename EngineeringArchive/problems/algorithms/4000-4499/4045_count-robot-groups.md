---
id: "4045"
slug: "count-robot-groups"
difficulty: "Medium"
category: "Algorithms"
tags: ["stack","array","monotonic-stack"]
ac_rate: 43.43905472636816
likes: 2
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-robot-groups/"
leetcode_com_url: "https://leetcode.com/problems/count-robot-groups/"
---

# 4045. 统计机器人组数 / Count Robot Groups

## 中文题目

给你一个 **严格递增** 的整数数组 `position`，其中 `position[i]` 是第 `i` 个机器人（下标从 0 开始）在时间 `t = 0` 时的初始位置。

另给你一个整数数组 `speed`，其中 `speed[i]` 是第 `i` 个机器人的恒定速度（单位：单位/秒），以及一个整数 `distance`。

时间是连续的，以秒为单位。速度为 `v` 的机器人或机器人组在任意 `t` 秒的时间间隔内向右移动 `v * t` 个单位。

每当两个机器人或组之间的距离至多为 `distance` 时，它们就会合并成一个机器人组。

如果多个机器人或机器人组在同一时间满足合并条件，则所有合并 **同时** 发生。具体而言，任何相邻位置相差至多为 `distance` 的相连机器人或组都会合并为一个机器人组。

合并后，生成的机器人组将继承该组中 **最右侧机器人** 的当前位置和速度。一旦合并，机器人将永不分离。

返回在所有可能的合并发生后剩余的组数。

如果数组中的每个元素都严格大于其前一个元素（如果存在），则该数组是 **严格递增** 的。

**示例 1：**

**输入：** position = \[1,5,6,20\], speed = \[4,3,2,3\], distance = 1

**输出：** 2

**解释：**

**![](https://assets.leetcode.com/uploads/2026/08/09/c4drawio.png)**

- 最初，组为 {R<sub>1</sub>}、{R<sub>2</sub>}、{R<sub>3</sub>} 和 {R<sub>4</sub>}。
- 在 `t = 0` 时，分别位于位置 5 和 6 的机器人 R<sub>2</sub> 和 R<sub>3</sub> 合并，因为它们相距 1 个单位。生成的组以最右侧机器人 R<sub>3</sub> 的位置和速度移动。现在的组为 {R<sub>1</sub>}、{R<sub>2</sub>, R<sub>3</sub>} 和 {R<sub>​4</sub>}。
- 随后在 `t = 2` 时，机器人 R<sub>1</sub> 追上组 {R<sub>2</sub>, R<sub>3</sub>} 并与其合并。现在的组为 {R<sub>1</sub>, R<sub>2</sub>, R<sub>3</sub>} 和 {R<sub>​4</sub>}。

因此，答案是 2。

**示例 2：**

**输入：** position = \[1,5,9\], speed = \[3,2,2\], distance = 2

**输出：** 2

**解释：**

**![](https://assets.leetcode.com/uploads/2026/08/09/c5.png)**

- 最初，组为 {R<sub>1</sub>}、{R<sub>2</sub>} 和 {R<sub>3</sub>}。
- 在 `t = 2` 时，机器人 R<sub>1</sub> 追上机器人 R<sub>2</sub> 并与其合并。生成的组以最右侧机器人 R<sub>2</sub> 的位置和速度移动。现在的组为 {R<sub>1</sub>, R<sub>2</sub>} 和 {R<sub>3</sub>}。

因此，答案是 2。

**示例 3：**

**输入：** position = \[9\], speed = \[8\], distance = 5

**输出：** 1

**解释：**

最初只有一个组。因此，答案是 1。

**提示：**

- `1 <= position.length == speed.length <= 105`
- `1 <= position[i], speed[i], distance <= 109`
- `position` 严格递增。

## English Statement

You are given a strictly increasing integer array `position`, where `position[i]` is the initial position of the `ith` robot at time `t = 0`.

You are also given an integer array `speed`, where `speed[i]` is the constant speed of the `ith` robot in units per second, and an integer `distance`.

Time is **continuous** and measured in seconds. A robot or group with speed `v` moves `v * t` units to the right over any interval of `t` seconds.

Whenever the distance between two robots or groups becomes at most `distance`, they merge into a single group.

If multiple robots or groups satisfy the merging condition at the same time, all merges happen **simultaneously**. In particular, every connected collection of robots or groups whose consecutive positions differ by at most `distance` merges into one group.

After a merge, the resulting group takes the current position and speed of the **rightmost robot** in that group. Once merged, robots never separate.

Return the number of groups remaining after all possible merges have occurred.

**Example 1:**

**Input:** position = \[1,5,6,20\], speed = \[4,3,2,3\], distance = 1

**Output:** 2

**Explanation:**

**![](https://assets.leetcode.com/uploads/2026/08/09/c4drawio.png)**

- Initially, the groups are {R<sub>1</sub>}, {R<sub>2</sub>}, {R<sub>3</sub>}, and {R<sub>​​​​​​​4</sub>}.
- At `t = 0`, the robots R<sub>2</sub> and R<sub>3</sub> at positions 5 and 6, respectively, merge because they are 1 unit apart. The resulting group moves with the position and speed of the rightmost robot R<sub>3</sub>. The groups are now {R<sub>1</sub>}, {R<sub>2</sub>, R<sub>3</sub>}, and {R<sub>​4</sub>}.
- Later at `t = 2`, the robot R<sub>1</sub> catches up to the group {R<sub>2</sub>, R<sub>3</sub>} and merges with it. The groups are now {R<sub>1</sub>, R<sub>2</sub>, R<sub>3</sub>} and {R<sub>​4</sub>}.

Thus, the answer is 2.

**Example 2:**

**Input:** position = \[1,5,9\], speed = \[3,2,2\], distance = 2

**Output:** 2

**Explanation:**

**![](https://assets.leetcode.com/uploads/2026/08/09/c5.png)**

- Initially, the groups are {R<sub>1</sub>}, {R<sub>2</sub>}, and {R<sub>3</sub>}.
- At `t = 2`, the robot R<sub>1</sub> catches up to the robot R<sub>2</sub> and merges with it. The resulting group moves with the position and speed of the rightmost robot R<sub>2</sub>. The groups are now {R<sub>1</sub>, R<sub>2</sub>} and {R<sub>3</sub>}.

Thus, the answer is 2.

**Example 3:**

**Input:** position = \[9\], speed = \[8\], distance = 5

**Output:** 1

**Explanation:**

Initially, there is only one group. Therefore, the answer is 1.

**Constraints:**

- `1 <= position.length == speed.length <= 105`
- `1 <= position[i], speed[i], distance <= 109`
- `position` is strictly increasing.

## Hints

- First process all merges at time `t = 0`. Each maximal block of robots whose consecutive gaps are at most `distance` becomes one group represented by its rightmost robot.
- Scan these groups from right to left, maintaining the speed of the nearest final group to the right. A faster group eventually catches it; a group with equal or lower speed remains separate and becomes the new nearest final group.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def countGroups(self, position: list[int], speed: list[int], distance: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int countGroups(vector<int>& position, vector<int>& speed, int distance) {
        
    }
};
```
