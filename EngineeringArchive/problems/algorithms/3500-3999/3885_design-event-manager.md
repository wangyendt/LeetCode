---
id: "3885"
slug: "design-event-manager"
difficulty: "Medium"
category: "Algorithms"
tags: ["design","array","hash-table","ordered-set","heap-priority-queue"]
ac_rate: 45.73300283286119
likes: 5
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/design-event-manager/"
leetcode_com_url: "https://leetcode.com/problems/design-event-manager/"
---

# 3885. 设计事件管理器 / Design Event Manager

## 中文题目

给你一组初始事件列表，其中每个事件有一个唯一的 `eventId` 和一个 `priority`（优先级）。

实现 `EventManager` 类：

- `EventManager(int[][] events)` 使用给定事件初始化管理器，其中 `events[i] = [eventIdi, priorityi]`。
- `void updatePriority(int eventId, int newPriority)` 更新具有 id 为 `eventId` 的 **活跃** 事件的优先级为 `newPriority`。
- `int pollHighest()` 移除并返回具有 **最高优先级** 的 **活跃事件** 的 `eventId`。如果有多个活动事件具有相同的优先级，则返回 `eventId` 最小的事件。如果没有活跃事件，则返回 -1。

如果一个事件没有被 `pollHighest()` 移除，则称其为 **活跃事件**。

**示例 1：**

**输入：**  
 \["EventManager", "pollHighest", "updatePriority", "pollHighest", "pollHighest"\]  
 \[\[\[\[5, 7\], \[2, 7\], \[9, 4\]\]\], \[\], \[9, 7\], \[\], \[\]\]

**输出：**  
 \[null, 2, null, 5, 9\]

**解释**

EventManager eventManager = new EventManager(\[\[5,7\], \[2,7\], \[9,4\]\]); // 使用三个事件初始化管理器  
 eventManager.pollHighest(); // 两个事件 5 和 2 的优先级均为 7，因此返回 id 最小的事件 2  
 eventManager.updatePriority(9, 7); // 将事件 9 的优先级更新为 7  
 eventManager.pollHighest(); // 剩下的优先级最高的事件是 5 和 9，返回 5  
 eventManager.pollHighest(); // 返回 9

**示例 2：**

**输入：**  
 \["EventManager", "pollHighest", "pollHighest", "pollHighest"\]  
 \[\[\[\[4, 1\], \[7, 2\]\]\], \[\], \[\], \[\]\]

**输出：**  
 \[null, 7, 4, -1\]

**解释**

EventManager eventManager = new EventManager(\[\[4,1\], \[7,2\]\]); // 使用两个事件初始化管理器  
 eventManager.pollHighest(); // 返回 7  
 eventManager.pollHighest(); // 返回 4  
 eventManager.pollHighest(); // 没有剩余事件，返回 -1

**提示：**

- `1 <= events.length <= 105`
- `events[i] = [eventId, priority]`
- `1 <= eventId <= 109`
- `1 <= priority <= 109`
- `events` 中的所有 `eventId` 值都是 **唯一的** 。
- `1 <= newPriority <= 109`
- 对每次调用 `updatePriority`，`eventId` 都指向一个 **活跃事件**。
- 对 `updatePriority` 和 `pollHighest` 的总调用次数最多为 `105` 次。

## English Statement

You are given an initial list of events, where each event has a unique `eventId` and a `priority`.

Implement the `EventManager` class:

- `EventManager(int[][] events)` Initializes the manager with the given events, where `events[i] = [eventIdi, priority​​​​​​​i]`.
- `void updatePriority(int eventId, int newPriority)` Updates the priority of the **active** event with id `eventId` to `newPriority`.
- `int pollHighest()` Removes and returns the `eventId` of the **active** event with the **highest** priority. If multiple active events have the same priority, return the **smallest** `eventId` among them. If there are no active events, return -1.

An event is called **active** if it has not been removed by `pollHighest()`.

**Example 1:**

**Input:**  
 \["EventManager", "pollHighest", "updatePriority", "pollHighest", "pollHighest"\]  
 \[\[\[\[5, 7\], \[2, 7\], \[9, 4\]\]\], \[\], \[9, 7\], \[\], \[\]\]

**Output:**  
 \[null, 2, null, 5, 9\]

**Explanation**

EventManager eventManager = new EventManager(\[\[5,7\], \[2,7\], \[9,4\]\]); // Initializes the manager with three events  
 eventManager.pollHighest(); // both events 5 and 2 have priority 7, so return the smaller id 2  
 eventManager.updatePriority(9, 7); // event 9 now has priority 7  
 eventManager.pollHighest(); // remaining highest priority events are 5 and 9, return 5  
 eventManager.pollHighest(); // return 9

**Example 2:**

**Input:**  
 \["EventManager", "pollHighest", "pollHighest", "pollHighest"\]  
 \[\[\[\[4, 1\], \[7, 2\]\]\], \[\], \[\], \[\]\]

**Output:**  
 \[null, 7, 4, -1\]

**Explanation**

EventManager eventManager = new EventManager(\[\[4,1\], \[7,2\]\]); // Initializes the manager with two events  
 eventManager.pollHighest(); // return 7  
 eventManager.pollHighest(); // return 4  
 eventManager.pollHighest(); // no events remain, return -1

**Constraints:**

- `1 <= events.length <= 105`
- `events[i] = [eventId, priority]`
- `1 <= eventId <= 109`
- `1 <= priority <= 109`
- All the values of `eventId` in `events` are **unique**.
- `1 <= newPriority <= 109`
- For every call to `updatePriority`, `eventId` refers to an **active** event.
- At most `105` calls in **total** will be made to `updatePriority` and `pollHighest`.

## Hints

- Push every new priority version into the heap without removing old ones.
- In `pollHighest`, keep popping until the top matches the live priority stored in the map.
- Use `{priority, -eventId}` ordering so the max-heap returns the highest priority first and the smallest `eventId` on ties.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class EventManager:

    def __init__(self, events: list[list[int]]):
        

    def updatePriority(self, eventId: int, newPriority: int) -> None:
        

    def pollHighest(self) -> int:
        


# Your EventManager object will be instantiated and called as such:
# obj = EventManager(events)
# obj.updatePriority(eventId,newPriority)
# param_2 = obj.pollHighest()
```

## C++ Starter Code

```cpp
class EventManager {
public:
    EventManager(vector<vector<int>>& events) {
        
    }
    
    void updatePriority(int eventId, int newPriority) {
        
    }
    
    int pollHighest() {
        
    }
};

/**
 * Your EventManager object will be instantiated and called as such:
 * EventManager* obj = new EventManager(events);
 * obj->updatePriority(eventId,newPriority);
 * int param_2 = obj->pollHighest();
 */
```
