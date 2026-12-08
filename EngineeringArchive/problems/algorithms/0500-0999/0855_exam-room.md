---
id: "855"
slug: "exam-room"
difficulty: "Medium"
category: "Algorithms"
tags: ["design","ordered-set","heap-priority-queue"]
ac_rate: 49.62932333047819
likes: 310
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/exam-room/"
leetcode_com_url: "https://leetcode.com/problems/exam-room/"
---

# 855. 考场就座 / Exam Room

## 中文题目

在考场里，有 `n` 个座位排成一行，编号为 `0` 到 `n - 1`。

当学生进入考场后，他必须坐在离最近的人最远的座位上。如果有多个这样的座位，他会坐在编号最小的座位上。(另外，如果考场里没有人，那么学生就坐在 `0` 号座位上。)

设计一个模拟所述考场的类。

实现 `ExamRoom` 类：

- `ExamRoom(int n)` 用座位的数量 `n` 初始化考场对象。
- `int seat()` 返回下一个学生将会入座的座位编号。
- `void leave(int p)` 指定坐在座位 `p` 的学生将离开教室。保证座位 `p` 上会有一位学生。

**示例 1：**

```
输入：
["ExamRoom", "seat", "seat", "seat", "seat", "leave", "seat"]
[[10], [], [], [], [], [4], []]
输出：
[null, 0, 9, 4, 2, null, 5]
解释：
ExamRoom examRoom = new ExamRoom(10);
examRoom.seat(); // 返回 0，房间里没有人，学生坐在 0 号座位。
examRoom.seat(); // 返回 9，学生最后坐在 9 号座位。
examRoom.seat(); // 返回 4，学生最后坐在 4 号座位。
examRoom.seat(); // 返回 2，学生最后坐在 2 号座位。
examRoom.leave(4);
examRoom.seat(); // 返回 5，学生最后坐在 5 号座位。
```

**提示：**

1. `1 <= n <= 109`
2. 保证有学生正坐在座位 `p` 上。
3. `seat` 和 `leave` 最多被调用 `104` 次。

## English Statement

There is an exam room with `n` seats in a single row labeled from `0` to `n - 1`.

When a student enters the room, they must sit in the seat that maximizes the distance to the closest person. If there are multiple such seats, they sit in the seat with the lowest number. If no one is in the room, then the student sits at seat number `0`.

Design a class that simulates the mentioned exam room.

Implement the `ExamRoom` class:

- `ExamRoom(int n)` Initializes the object of the exam room with the number of the seats `n`.
- `int seat()` Returns the label of the seat at which the next student will set.
- `void leave(int p)` Indicates that the student sitting at seat `p` will leave the room. It is guaranteed that there will be a student sitting at seat `p`.

**Example 1:**

```
Input
["ExamRoom", "seat", "seat", "seat", "seat", "leave", "seat"]
[[10], [], [], [], [], [4], []]
Output
[null, 0, 9, 4, 2, null, 5]

Explanation
ExamRoom examRoom = new ExamRoom(10);
examRoom.seat(); // return 0, no one is in the room, then the student sits at seat number 0.
examRoom.seat(); // return 9, the student sits at the last seat number 9.
examRoom.seat(); // return 4, the student sits at the last seat number 4.
examRoom.seat(); // return 2, the student sits at the last seat number 2.
examRoom.leave(4);
examRoom.seat(); // return 5, the student sits at the last seat number 5.

```

**Constraints:**

- `1 <= n <= 109`
- It is guaranteed that there is a student sitting at seat `p`.
- At most `104` calls will be made to `seat` and `leave`.

## Hints

_No hints available._

## Similar Questions

- [到最近的人的最大距离](https://leetcode.cn/problems/maximize-distance-to-closest-person/) (Medium)

## Python3 Starter Code

```python
class ExamRoom:

    def __init__(self, n: int):
        

    def seat(self) -> int:
        

    def leave(self, p: int) -> None:
        


# Your ExamRoom object will be instantiated and called as such:
# obj = ExamRoom(n)
# param_1 = obj.seat()
# obj.leave(p)
```

## C++ Starter Code

```cpp
class ExamRoom {
public:
    ExamRoom(int n) {
        
    }
    
    int seat() {
        
    }
    
    void leave(int p) {
        
    }
};

/**
 * Your ExamRoom object will be instantiated and called as such:
 * ExamRoom* obj = new ExamRoom(n);
 * int param_1 = obj->seat();
 * obj->leave(p);
 */
```
