---
id: "352"
slug: "data-stream-as-disjoint-intervals"
difficulty: "Hard"
category: "Algorithms"
tags: ["union-find","design","hash-table","binary-search","data-stream","ordered-set"]
ac_rate: 66.53943445659048
likes: 210
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/data-stream-as-disjoint-intervals/"
leetcode_com_url: "https://leetcode.com/problems/data-stream-as-disjoint-intervals/"
---

# 352. 将数据流变为多个不相交区间 / Data Stream as Disjoint Intervals

## 中文题目

给你一个由非负整数组成的数据流输入 `a1, a2, ..., an`，请你将目前为止看到的数字汇总为一组不相交的区间列表。

实现 `SummaryRanges` 类：

- `SummaryRanges()` 初始化一个空的数据流对象。
- `void addNum(int value)` 将整数 `value` 添加到数据流中。
- `int[][] getIntervals()` 返回当前数据流中的整数汇总为一组不相交的区间列表 `[starti, endi]`。答案应按 `starti` 升序排序。

**示例 1：**

```
输入
["SummaryRanges", "addNum", "getIntervals", "addNum", "getIntervals", "addNum", "getIntervals", "addNum", "getIntervals", "addNum", "getIntervals"]
[[], [1], [], [3], [], [7], [], [2], [], [6], []]
输出
[null, null, [[1, 1]], null, [[1, 1], [3, 3]], null, [[1, 1], [3, 3], [7, 7]], null, [[1, 3], [7, 7]], null, [[1, 3], [6, 7]]]

解释
SummaryRanges summaryRanges = new SummaryRanges();
summaryRanges.addNum(1);      // arr = [1]
summaryRanges.getIntervals(); // 返回 [[1, 1]]
summaryRanges.addNum(3);      // arr = [1, 3]
summaryRanges.getIntervals(); // 返回 [[1, 1], [3, 3]]
summaryRanges.addNum(7);      // arr = [1, 3, 7]
summaryRanges.getIntervals(); // 返回 [[1, 1], [3, 3], [7, 7]]
summaryRanges.addNum(2);      // arr = [1, 2, 3, 7]
summaryRanges.getIntervals(); // 返回 [[1, 3], [7, 7]]
summaryRanges.addNum(6);      // arr = [1, 2, 3, 6, 7]
summaryRanges.getIntervals(); // 返回 [[1, 3], [6, 7]]
```

**提示：**

- `0 <= value <= 104`
- 最多会调用 `addNum` 和 `getIntervals` 方法 `3 * 104` 次。
- 最多会调用 `getIntervals` 方法 `102` 次。

**进阶：**如果存在大量合并，并且与数据流的大小相比，不相交区间的数量很小，该怎么办?

## English Statement

Given a data stream input of non-negative integers `a1, a2, ..., an`, summarize the numbers seen so far as a list of disjoint intervals.

Implement the `SummaryRanges` class:

- `SummaryRanges()` Initializes the object with an empty stream.
- `void addNum(int value)` Adds the integer `value` to the stream.
- `int[][] getIntervals()` Returns a summary of the integers in the stream currently as a list of disjoint intervals `[starti, endi]`. The answer should be sorted by `starti`.

**Example 1:**

```
Input
["SummaryRanges", "addNum", "getIntervals", "addNum", "getIntervals", "addNum", "getIntervals", "addNum", "getIntervals", "addNum", "getIntervals"]
[[], [1], [], [3], [], [7], [], [2], [], [6], []]
Output
[null, null, [[1, 1]], null, [[1, 1], [3, 3]], null, [[1, 1], [3, 3], [7, 7]], null, [[1, 3], [7, 7]], null, [[1, 3], [6, 7]]]

Explanation
SummaryRanges summaryRanges = new SummaryRanges();
summaryRanges.addNum(1);      // arr = [1]
summaryRanges.getIntervals(); // return [[1, 1]]
summaryRanges.addNum(3);      // arr = [1, 3]
summaryRanges.getIntervals(); // return [[1, 1], [3, 3]]
summaryRanges.addNum(7);      // arr = [1, 3, 7]
summaryRanges.getIntervals(); // return [[1, 1], [3, 3], [7, 7]]
summaryRanges.addNum(2);      // arr = [1, 2, 3, 7]
summaryRanges.getIntervals(); // return [[1, 3], [7, 7]]
summaryRanges.addNum(6);      // arr = [1, 2, 3, 6, 7]
summaryRanges.getIntervals(); // return [[1, 3], [6, 7]]
```

**Constraints:**

- `0 <= value <= 104`
- At most `3 * 104` calls will be made to `addNum` and `getIntervals`.
- At most `102` calls will be made to `getIntervals`.

**Follow up:** What if there are lots of merges and the number of disjoint intervals is small compared to the size of the data stream?

## Hints

_No hints available._

## Similar Questions

- [汇总区间](https://leetcode.cn/problems/summary-ranges/) (Easy)
- [寻找右区间](https://leetcode.cn/problems/find-right-interval/) (Medium)
- [Range 模块](https://leetcode.cn/problems/range-module/) (Hard)
- [Design an Application Monitoring System](https://leetcode.cn/problems/design-an-application-monitoring-system/) (Hard)
- [统计区间中的整数数目](https://leetcode.cn/problems/count-integers-in-intervals/) (Hard)

## Python3 Starter Code

```python
class SummaryRanges:

    def __init__(self):
        

    def addNum(self, value: int) -> None:
        

    def getIntervals(self) -> list[list[int]]:
        


# Your SummaryRanges object will be instantiated and called as such:
# obj = SummaryRanges()
# obj.addNum(value)
# param_2 = obj.getIntervals()
```

## C++ Starter Code

```cpp
class SummaryRanges {
public:
    SummaryRanges() {
        
    }
    
    void addNum(int value) {
        
    }
    
    vector<vector<int>> getIntervals() {
        
    }
};

/**
 * Your SummaryRanges object will be instantiated and called as such:
 * SummaryRanges* obj = new SummaryRanges();
 * obj->addNum(value);
 * vector<vector<int>> param_2 = obj->getIntervals();
 */
```
