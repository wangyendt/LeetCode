---
id: "LCR 074"
slug: "SsGoHC"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","sorting"]
ac_rate: 56.021335208956096
likes: 73
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/SsGoHC/"
leetcode_com_url: "https://leetcode.com/problems/SsGoHC/"
---

# LCR 074. 合并区间

## 中文题目

以数组 `intervals` 表示若干个区间的集合，其中单个区间为 `intervals[i] = [starti, endi]` 。请你合并所有重叠的区间，并返回一个不重叠的区间数组，该数组需恰好覆盖输入中的所有区间。

**示例 1：**

```
输入：intervals = [[1,3],[2,6],[8,10],[15,18]]
输出：[[1,6],[8,10],[15,18]]
解释：区间 [1,3] 和 [2,6] 重叠, 将它们合并为 [1,6].
```

**示例 2：**

```
输入：intervals = [[1,4],[4,5]]
输出：[[1,5]]
解释：区间 [1,4] 和 [4,5] 可被视为重叠区间。
```

**提示：**

- `1 <= intervals.length <= 104`
- `intervals[i].length == 2`
- `0 <= starti <= endi <= 104`

注意：本题与主站 56 题相同： [https://leetcode.cn/problems/merge-intervals/](https://leetcode.cn/problems/merge-intervals/)

## English Statement

English description is not available for the problem. Please switch to Chinese.

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<vector<int>> merge(vector<vector<int>>& intervals) {

    }
};
```
