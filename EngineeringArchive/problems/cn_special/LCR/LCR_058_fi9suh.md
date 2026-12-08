---
id: "LCR 058"
slug: "fi9suh"
difficulty: "Medium"
category: "Algorithms"
tags: ["design","segment-tree","binary-search","ordered-set"]
ac_rate: 61.13663906281559
likes: 71
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/fi9suh/"
leetcode_com_url: "https://leetcode.com/problems/fi9suh/"
---

# LCR 058. 我的日程安排表 I

## 中文题目

请实现一个 `MyCalendar` 类来存放你的日程安排。如果要添加的时间内没有其他安排，则可以存储这个新的日程安排。

`MyCalendar` 有一个 `book(int start, int end)`方法。它意味着在 start 到 end 时间内增加一个日程安排，注意，这里的时间是半开区间，即 `[start, end)`, 实数 `x` 的范围为， `start <= x < end`。

当两个日程安排有一些时间上的交叉时（例如两个日程安排都在同一时间内），就会产生重复预订。

每次调用 `MyCalendar.book`方法时，如果可以将日程安排成功添加到日历中而不会导致重复预订，返回 `true`。否则，返回 `false` 并且不要将该日程安排添加到日历中。

请按照以下步骤调用 `MyCalendar` 类: `MyCalendar cal = new MyCalendar();` `MyCalendar.book(start, end)`

**示例 1：**

```
输入:
["MyCalendar","book","book","book"]
[[],[10,20],[15,25],[20,30]]
输出: [null,true,false,true]
解释: 
MyCalendar myCalendar = new MyCalendar();
MyCalendar.book(10, 20); // returns true 
MyCalendar.book(15, 25); // returns false ，第二个日程安排不能添加到日历中，因为时间 15 已经被第一个日程安排预定了
MyCalendar.book(20, 30); // returns true ，第三个日程安排可以添加到日历中，因为第一个日程安排并不包含时间 20 
```

**提示：**

- 每个测试用例，调用 `MyCalendar.book` 函数最多不超过 `1000`次。
- `0 <= start < end <= 109`

注意：本题与主站 729 题相同： [https://leetcode.cn/problems/my-calendar-i/](https://leetcode.cn/problems/my-calendar-i/)

## English Statement

English description is not available for the problem. Please switch to Chinese.

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class MyCalendar:

    def __init__(self):


    def book(self, start: int, end: int) -> bool:



# Your MyCalendar object will be instantiated and called as such:
# obj = MyCalendar()
# param_1 = obj.book(start,end)
```

## C++ Starter Code

```cpp
class MyCalendar {
public:
    MyCalendar() {

    }
    
    bool book(int start, int end) {

    }
};

/**
 * Your MyCalendar object will be instantiated and called as such:
 * MyCalendar* obj = new MyCalendar();
 * bool param_1 = obj->book(start,end);
 */
```
