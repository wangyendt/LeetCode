---
id: "2960"
slug: "count-tested-devices-after-test-operations"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","counting","simulation"]
ac_rate: 86.0061047194177
likes: 46
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-tested-devices-after-test-operations/"
leetcode_com_url: "https://leetcode.com/problems/count-tested-devices-after-test-operations/"
---

# 2960. 统计已测试设备 / Count Tested Devices After Test Operations

## 中文题目

给你一个长度为 `n` 、下标从 **0** 开始的整数数组 `batteryPercentages` ，表示 `n` 个设备的电池百分比。

你的任务是按照顺序测试每个设备 `i`，执行以下测试操作：

- 如果 `batteryPercentages[i]` **大于** `0`：

  - **增加** 已测试设备的计数。
  - 将下标 `j` 在 `[i + 1, n - 1]` 的所有设备的电池百分比减少 `1`，确保它们的电池百分比 **不会低于** `0` ，即 `batteryPercentages[j] = max(0, batteryPercentages[j] - 1)`。
  - 移动到下一个设备。
- 否则，移动到下一个设备而不执行任何测试。

返回一个整数，表示按顺序执行测试操作后 **已测试设备** 的数量。

**示例 1：**

```
输入：batteryPercentages = [1,1,2,1,3]
输出：3
解释：按顺序从设备 0 开始执行测试操作：
在设备 0 上，batteryPercentages[0] > 0 ，现在有 1 个已测试设备，batteryPercentages 变为 [1,0,1,0,2] 。
在设备 1 上，batteryPercentages[1] == 0 ，移动到下一个设备而不进行测试。
在设备 2 上，batteryPercentages[2] > 0 ，现在有 2 个已测试设备，batteryPercentages 变为 [1,0,1,0,1] 。
在设备 3 上，batteryPercentages[3] == 0 ，移动到下一个设备而不进行测试。
在设备 4 上，batteryPercentages[4] > 0 ，现在有 3 个已测试设备，batteryPercentages 保持不变。
因此，答案是 3 。
```

**示例 2：**

```
输入：batteryPercentages = [0,1,2]
输出：2
解释：按顺序从设备 0 开始执行测试操作：
在设备 0 上，batteryPercentages[0] == 0 ，移动到下一个设备而不进行测试。
在设备 1 上，batteryPercentages[1] > 0 ，现在有 1 个已测试设备，batteryPercentages 变为 [0,1,1] 。
在设备 2 上，batteryPercentages[2] > 0 ，现在有 2 个已测试设备，batteryPercentages 保持不变。
因此，答案是 2 。
```

**提示：**

- ` 1 <= n == batteryPercentages.length <= 100  `
- `0 <= batteryPercentages[i] <= 100`

## English Statement

You are given a **0-indexed** integer array `batteryPercentages` having length `n`, denoting the battery percentages of `n` **0-indexed** devices.

Your task is to test each device `i` **in order** from `0` to `n - 1`, by performing the following test operations:

- If `batteryPercentages[i]` is **greater** than `0`:

  - **Increment** the count of tested devices.
  - **Decrease** the battery percentage of all devices with indices `j` in the range `[i + 1, n - 1]` by `1`, ensuring their battery percentage **never goes below** `0`, i.e, `batteryPercentages[j] = max(0, batteryPercentages[j] - 1)`.
  - Move to the next device.
- Otherwise, move to the next device without performing any test.

Return *an integer denoting the number of devices that will be tested after performing the test operations in order.*

**Example 1:**

```
Input: batteryPercentages = [1,1,2,1,3]
Output: 3
Explanation: Performing the test operations in order starting from device 0:
At device 0, batteryPercentages[0] > 0, so there is now 1 tested device, and batteryPercentages becomes [1,0,1,0,2].
At device 1, batteryPercentages[1] == 0, so we move to the next device without testing.
At device 2, batteryPercentages[2] > 0, so there are now 2 tested devices, and batteryPercentages becomes [1,0,1,0,1].
At device 3, batteryPercentages[3] == 0, so we move to the next device without testing.
At device 4, batteryPercentages[4] > 0, so there are now 3 tested devices, and batteryPercentages stays the same.
So, the answer is 3.
```

**Example 2:**

```
Input: batteryPercentages = [0,1,2]
Output: 2
Explanation: Performing the test operations in order starting from device 0:
At device 0, batteryPercentages[0] == 0, so we move to the next device without testing.
At device 1, batteryPercentages[1] > 0, so there is now 1 tested device, and batteryPercentages becomes [0,1,1].
At device 2, batteryPercentages[2] > 0, so there are now 2 tested devices, and batteryPercentages stays the same.
So, the answer is 2.
```

**Constraints:**

- ` 1 <= n == batteryPercentages.length <= 100  `
- `0 <= batteryPercentages[i] <= 100`

## Hints

- One solution is simulating the operations as explained in the problem statement, and it works in `O(n2)` time.
- While going through the devices, you can maintain the number of previously tested devices, and the current device can be tested if `batteryPercentages[i]` is greater than the number of tested devices.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def countTestedDevices(self, batteryPercentages: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int countTestedDevices(vector<int>& batteryPercentages) {
        
    }
};
```
