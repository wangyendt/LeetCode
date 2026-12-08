---
id: "2276"
slug: "count-integers-in-intervals"
difficulty: "Hard"
category: "Algorithms"
tags: ["design","segment-tree","ordered-set"]
ac_rate: 49.65186751233263
likes: 113
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/count-integers-in-intervals/"
leetcode_com_url: "https://leetcode.com/problems/count-integers-in-intervals/"
---

# 2276. 统计区间中的整数数目 / Count Integers in Intervals

## 中文题目

给你区间的 **空** 集，请你设计并实现满足要求的数据结构：

- **新增：**添加一个区间到这个区间集合中。
- **统计：**计算出现在 **至少一个** 区间中的整数个数。

实现 `CountIntervals` 类：

- `CountIntervals()` 使用区间的空集初始化对象
- `void add(int left, int right)` 添加区间 `[left, right]` 到区间集合之中。
- `int count()` 返回出现在 **至少一个** 区间中的整数个数。

**注意：**区间 `[left, right]` 表示满足 `left <= x <= right` 的所有整数 `x` 。

**示例 1：**

```
输入
["CountIntervals", "add", "add", "count", "add", "count"]
[[], [2, 3], [7, 10], [], [5, 8], []]
输出
[null, null, null, 6, null, 8]

解释
CountIntervals countIntervals = new CountIntervals(); // 用一个区间空集初始化对象
countIntervals.add(2, 3);  // 将 [2, 3] 添加到区间集合中
countIntervals.add(7, 10); // 将 [7, 10] 添加到区间集合中
countIntervals.count();    // 返回 6
                           // 整数 2 和 3 出现在区间 [2, 3] 中
                           // 整数 7、8、9、10 出现在区间 [7, 10] 中
countIntervals.add(5, 8);  // 将 [5, 8] 添加到区间集合中
countIntervals.count();    // 返回 8
                           // 整数 2 和 3 出现在区间 [2, 3] 中
                           // 整数 5 和 6 出现在区间 [5, 8] 中
                           // 整数 7 和 8 出现在区间 [5, 8] 和区间 [7, 10] 中
                           // 整数 9 和 10 出现在区间 [7, 10] 中
```

**提示：**

- `1 <= left <= right <= 109`
- 最多调用 `add` 和 `count` 方法 **总计** `105` 次
- 调用 `count` 方法至少一次

## English Statement

Given an **empty** set of intervals, implement a data structure that can:

- **Add** an interval to the set of intervals.
- **Count** the number of integers that are present in **at least one** interval.

Implement the `CountIntervals` class:

- `CountIntervals()` Initializes the object with an empty set of intervals.
- `void add(int left, int right)` Adds the interval `[left, right]` to the set of intervals.
- `int count()` Returns the number of integers that are present in **at least one** interval.

**Note** that an interval `[left, right]` denotes all the integers `x` where `left <= x <= right`.

**Example 1:**

```
Input
["CountIntervals", "add", "add", "count", "add", "count"]
[[], [2, 3], [7, 10], [], [5, 8], []]
Output
[null, null, null, 6, null, 8]

Explanation
CountIntervals countIntervals = new CountIntervals(); // initialize the object with an empty set of intervals. 
countIntervals.add(2, 3);  // add [2, 3] to the set of intervals.
countIntervals.add(7, 10); // add [7, 10] to the set of intervals.
countIntervals.count();    // return 6
                           // the integers 2 and 3 are present in the interval [2, 3].
                           // the integers 7, 8, 9, and 10 are present in the interval [7, 10].
countIntervals.add(5, 8);  // add [5, 8] to the set of intervals.
countIntervals.count();    // return 8
                           // the integers 2 and 3 are present in the interval [2, 3].
                           // the integers 5 and 6 are present in the interval [5, 8].
                           // the integers 7 and 8 are present in the intervals [5, 8] and [7, 10].
                           // the integers 9 and 10 are present in the interval [7, 10].
```

**Constraints:**

- `1 <= left <= right <= 109`
- At most `105` calls **in total** will be made to `add` and `count`.
- At least **one** call will be made to `count`.

## Hints

- How can you efficiently add intervals to the set of intervals? Can a data structure like a Binary Search Tree help?
- How can you ensure that the intervals present in the set are non-overlapping? Try merging the overlapping intervals whenever a new interval is added.
- How can you update the count of integers present in at least one interval when a new interval is added to the set?

## Similar Questions

- [合并区间](https://leetcode.cn/problems/merge-intervals/) (Medium)
- [插入区间](https://leetcode.cn/problems/insert-interval/) (Medium)
- [将数据流变为多个不相交区间](https://leetcode.cn/problems/data-stream-as-disjoint-intervals/) (Hard)
- [我的日程安排表 III](https://leetcode.cn/problems/my-calendar-iii/) (Hard)

## Python3 Starter Code

```python
class CountIntervals:

    def __init__(self):
        

    def add(self, left: int, right: int) -> None:
        

    def count(self) -> int:
        


# Your CountIntervals object will be instantiated and called as such:
# obj = CountIntervals()
# obj.add(left,right)
# param_2 = obj.count()
```

## C++ Starter Code

```cpp
class CountIntervals {
public:
    CountIntervals() {
        
    }
    
    void add(int left, int right) {
        
    }
    
    int count() {
        
    }
};

/**
 * Your CountIntervals object will be instantiated and called as such:
 * CountIntervals* obj = new CountIntervals();
 * obj->add(left,right);
 * int param_2 = obj->count();
 */
```
