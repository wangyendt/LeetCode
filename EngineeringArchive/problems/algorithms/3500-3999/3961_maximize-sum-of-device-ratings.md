---
id: "3961"
slug: "maximize-sum-of-device-ratings"
difficulty: "Medium"
category: "Algorithms"
tags: []
ac_rate: 59.45544554455446
likes: 1
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximize-sum-of-device-ratings/"
leetcode_com_url: "https://leetcode.com/problems/maximize-sum-of-device-ratings/"
---

# 3961. 设备评分的最大和 / Maximize Sum of Device Ratings

## 中文题目

给你一个大小为 `m × n` 的二维整数数组 `units`，其中 `units[i][j]` 表示第 `i` 个设备中第 `j` 个单元的容量。每个设备 **恰好** 包含 `n` 个单元。

设备的 **评分** 是其所有单元中的 **最小** 容量。

你可以执行以下操作任意次（包括零次）：

- 选择一个以前 **从未** 被用作源的设备 `i`。
- 从设备 `i` 中 **恰好** 移除一个单元，并将其添加到 **任意** 其他设备中。
- 然后将设备 `i` 标记为已使用，这样它就不能再被选作源。

返回在进行任意次数的此类操作后，所有设备的评分之和的 **最大** 可能值。

**注意：**

- 设备可以接收来自多个设备的单元，无论它们是否已被选择过。
- 空设备的评分为 0。

**示例 1：**

**输入：** units = \[\[1,3\],\[2,2\]\]

**输出：** 4

**解释：**

- 选择设备 `i = 0` 并将 `units[0][0] = 1` 转移到设备 `i = 1`。
- 转移后，评分为：

  - 设备 `0 = [3]`：`rating[0] = 3`
  - 设备 `1 = [2, 2, 1]`：`rating[1] = 1`
- 因此，评分之和为 `3 + 1 = 4`。

**示例 2：**

**输入：** units = \[\[1,2,3\],\[4,5,6\]\]

**输出：** 6

**解释：**

- 选择设备 `i = 1` 并将 `units[1][0] = 4` 转移到设备 `i = 0`。
- 转移后，评分为：

  - 设备 `0 = [1, 2, 3, 4]`：`rating[0] = 1`
  - 设备 `1 = [5, 6]`：`rating[1] = 5`
- 因此，评分之和为 `1 + 5 = 6`。

**示例 3：**

**输入：** units = \[\[5,5,5\],\[1,1,1\]\]

**输出：** 6

**解释：**

- 没有任何转移能增加评分之和。因此，评分之和为 `5 + 1 = 6`。

**提示：**

- `1 <= m == units.length <= 105`
- `1 <= n == units[i].length <= 105`
- `m * n <= 2 * 105`
- `1 <= units[i][j] <= 105`

## English Statement

You are given a 2D integer array `units` of size `m × n` where `units[i][j]` represents the capacity of the `jth` unit in the `ith` device. Each device contains **exactly** `n` units.

The **rating** of a device is the **minimum** capacity among all its units.

You may perform the following operation any number of times (including zero):

- Choose a device `i` that has **not been** used as a source before.
- Remove **exactly** one unit from device `i` and add it to **any** different device.
- Then mark device `i` as used, so it cannot be chosen again as a source.

Return the **maximum** possible sum of the ratings of all devices after any number of such operations.

**Note:**

- Devices can receive units from multiple devices, regardless of whether they have been selected.
- The rating of an empty device is 0.

**Example 1:**

**Input:** units = \[\[1,3\],\[2,2\]\]

**Output:** 4

**Explanation:**

- ​​​​​​​​​​​​​​Select device `i = 0` and transfer `units[0][0] = 1` to device `i = 1`.
- After the transfer, the ratings are:

  - Device `0 = [3]`: `rating[0] = 3`
  - Device `1 = [2, 2, 1]`: `rating[1] = 1`
- Thus, the sum of ratings is `3 + 1 = 4`.

**Example 2:**

**Input:** units = \[\[1,2,3\],\[4,5,6\]\]

**Output:** 6

**Explanation:**

- Select device `i = 1` and transfer `units[1][0] = 4` to device `i = 0`.
- After the transfer, the ratings are:

  - Device `0 = [1, 2, 3, 4]`: `rating[0] = 1`
  - Device `1 = [5, 6]`: `rating[1] = 5`
- Thus, the sum of ratings is `1 + 5 = 6`.

**Example 3:**

**Input:** units = \[\[5,5,5\],\[1,1,1\]\]

**Output:** 6

**Explanation:**

- No transfers increase the sum of ratings. Thus, the sum of ratings is `5 + 1 = 6`.

**Constraints:**

- `1 <= m == units.length <= 105`
- `1 <= n == units[i].length <= 105`
- `m * n <= 2 * 105`
- `1 <= units[i][j] <= 105`

## Hints

- For each device, only its smallest and second-smallest capacities can affect the answer.
- To improve a device’s rating, remove its smallest unit. Send all removed units to one device, which acts as the destination for the smallest capacities.
- The destination device’s final rating is the smallest capacity among all devices. To maximize the remaining contribution, choose as the destination the device with the smallest second-smallest capacity.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maxRatings(self, units: List[List[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long maxRatings(vector<vector<int>>& units) {
        
    }
};
```
