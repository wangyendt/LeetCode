---
id: "4001"
slug: "aggregate-two-time-series"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","two-pointers"]
ac_rate: 70.4443013522215
likes: 3
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/aggregate-two-time-series/"
leetcode_com_url: "https://leetcode.com/problems/aggregate-two-time-series/"
---

# 4001. 聚合两个时间序列 / Aggregate Two Time Series

## 中文题目

给你两个二维整数数组 `series1` 和 `series2`。

两个序列中的每个元素都表示为 `[timestamp, value]`，其中：

- `timestamp` 是表示时间的整数。
- `value` 是表示该时间点对应值的整数。

每个数组都按照 `timestamp` 的 **严格递增** 顺序排列。

若某个序列中某个时间戳 **缺失** ，且该序列中存在更晚的时间戳，则将该缺失时间戳的值设为下一个更晚时间戳对应的值。否则，该时间点的值视为 0。

**聚合序列** 通过以下方式构造：对于两个序列中出现过的每个时间戳，将两个序列在该时间戳对应的值相加。

返回聚合后的序列，格式为二维整数数组 `[timestamp, summedValue]`，并按照 `timestamp` **严格递增** 排序。

如果一个数组中的每个元素都严格大于前一个元素，则称该数组为 **严格递增** 。

**示例 1：**

**输入：** series1 = \[\[1,3\],\[4,1\]\], series2 = \[\[2,2\],\[5,2\]\]

**输出：** \[\[1,5\],\[2,3\],\[4,3\],\[5,2\]\]

**解释：**

| 时间戳 | `series1` | `series2` | `summedValue` |
| --- | --- | --- | --- |
| 1 | 3 | 2 | 5 |
| 2 | 1 | 2 | 3 |
| 4 | 1 | 2 | 3 |
| 5 | 0 | 2 | 2 |

因此，聚合后的序列为 `[[1, 5], [2, 3], [4, 3], [5, 2]]`。

**示例 2：**

**输入：** series1 = \[\[1,5\],\[3,1\]\], series2 = \[\[2,2\]\]

**输出：** \[\[1,7\],\[2,3\],\[3,1\]\]

**解释：**

| 时间戳 | `series1` | `series2` | `summedValue` |
| --- | --- | --- | --- |
| 1 | 5 | 2 | 7 |
| 2 | 1 | 2 | 3 |
| 3 | 1 | 0 | 1 |

因此，聚合后的序列为 `[[1, 7], [2, 3], [3, 1]]`。

**示例 3：**

**输入：** series1 = \[\[1,5\]\], series2 = \[\[1000000000,2\]\]

**输出：** \[\[1,7\],\[1000000000,2\]\]

**解释：**

在时间戳 1 处，`series2` 中下一个可用时间戳是 1000000000，其值为 2。在时间戳 1000000000 处，`series1` 中不存在更晚的时间戳，因此其值为 0。最终结果只包含至少出现在两个序列之一中的时间戳。

**提示：**

- `1 <= series1.length, series2.length <= 105`
- `series1[i].length == series2[i].length == 2`
- `1 <= series1[i][0], series2[i][0] <= 109`
- `1 <= series1[i][1], series2[i][1] <= 109`
- 每个序列都按照 `timestamp` 严格递增排序。

## English Statement

You are given two 2D integer arrays `series1` and `series2`.

Each element in both series is of the form `[timestamp, value]`, where:

- `timestamp` is an integer representing the time.
- `value` is an integer representing the value at that timestamp.

Each array is sorted in strictly increasing order of `timestamp`.

For any timestamp **not present** in a series, its value is taken from the **next available timestamp** in the same series if one exists. Otherwise, its value is considered 0.

The **aggregated series** is formed by summing the corresponding values from both series at every timestamp that appears in either series.

Return the **aggregated series** as a 2D integer array of `[timestamp, summedValue]` pairs, sorted in **strictly increasing** order of timestamp.

**Example 1:**

**Input:** series1 = \[\[1,3\],\[4,1\]\], series2 = \[\[2,2\],\[5,2\]\]

**Output:** \[\[1,5\],\[2,3\],\[4,3\],\[5,2\]\]

**Explanation:**

| Timestamp | `series1` | `series2` | `summedValue` |
| --- | --- | --- | --- |
| 1 | 3 | 2 | 5 |
| 2 | 1 | 2 | 3 |
| 4 | 1 | 2 | 3 |
| 5 | 0 | 2 | 2 |

Thus, the aggregated series is `[[1, 5], [2, 3], [4, 3], [5, 2]]`.

**Example 2:**

**Input:** series1 = \[\[1,5\],\[3,1\]\], series2 = \[\[2,2\]\]

**Output:** \[\[1,7\],\[2,3\],\[3,1\]\]

**Explanation:**

| Timestamp | `series1` | `series2` | `summedValue` |
| --- | --- | --- | --- |
| 1 | 5 | 2 | 7 |
| 2 | 1 | 2 | 3 |
| 3 | 1 | 0 | 1 |

Thus, the aggregated series is `[[1, 7], [2, 3], [3, 1]]`.

**Example 3:**

**Input:** series1 = \[\[1,5\]\], series2 = \[\[1000000000,2\]\]

**Output:** \[\[1,7\],\[1000000000,2\]\]

**Explanation:**

At timestamp 1, the next available value in `series2` is 2 at timestamp 1000000000. At timestamp 1000000000, there is no later timestamp in `series1`, so its value is 0. Only timestamps that appear in at least one of the two series are included.

**Constraints:**

- `1 <= series1.length, series2.length <= 105`
- `series1[i].length == series2[i].length == 2`
- `1 <= series1[i][0], series2[i][0] <= 109`
- `1 <= series1[i][1], series2[i][1] <= 109`
- Each series is sorted in strictly increasing order of `timestamp`.

## Hints

- Merge the timestamps from both series in increasing order, similarly to the merge step of merge sort.
- Because a missing timestamp uses the next available value, process the merged timestamps from right to left while maintaining the next available value in each series.
- At each timestamp, update the maintained value for every series containing that timestamp, then add the two maintained values to the answer.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def aggregateTimeSeries(self, series1: list[list[int]], series2: list[list[int]]) -> list[list[int]]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<vector<int>> aggregateTimeSeries(vector<vector<int>>& series1, vector<vector<int>>& series2) {
        
    }
};
```
