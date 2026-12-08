---
id: "4080"
slug: "design-bus-seat-booking-system"
difficulty: "Medium"
category: "Algorithms"
tags: []
ac_rate: 52.34410559854347
likes: 1
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/design-bus-seat-booking-system/"
leetcode_com_url: "https://leetcode.com/problems/design-bus-seat-booking-system/"
---

# 4080. 设计公交车座位预订系统 / Design Bus Seat Booking System

## 中文题目

请你设计一个公交车座位预订系统。

公交车共有 `n` 排座位。每一排有四个座位，分别标记为 `"A"`、`"B"`、`"C"` 和 `"D"`。

座位 `"A"` 和 `"D"` 是 **靠窗** 座位；座位 `"B"` 和 `"C"` 是 **中间** 座位。在每一排中，座位 `"A"` 与座位 `"B"` **相邻**，座位 `"D"` 与座位 `"C"` **相邻**。

预订规则如下：

- 预订一个 **中间** 座位（`"B"` 或 `"C"`）始终需要 1 秒。
- 预订一个 **靠窗** 座位（`"A"` 或 `"D"`）时，如果与其 **相邻的中间** 座位 **尚未** 被预订，则需要 1 秒；如果相邻的中间座位 **已经** 被预订，则需要 3 秒（额外增加 2 秒延迟）。

一个座位由形如 `"A1"` 或 `"D20"` 的字符串表示，即一个从 `A` 到 `D` 的字母，后跟其所在的排号。

实现 `BusBooking` 类：

- `BusBooking(int n)`：使用 `n` 排**空**座位初始化系统。
- `void toggle(string seat)`：如果 `seat` 尚未被预订，则预订该座位；如果已经被预订，则释放该座位。
- `int getTotalTime()`：返回预订当前 **所有** 已预订座位所需的总时间（秒），预订顺序按照这些座位对应的 `toggle` 调用顺序。如果当前没有已预订座位，则返回 0。
- `int getMinTime()`：返回预订当前 **所有** 已预订座位所需的 **最小** 总时间（秒），可以任意调整这些座位的预订顺序。如果当前没有已预订座位，则返回 0。

**注意：**一个座位的时间开销会在其被预订时确定，取决于当时其他座位的预订状态。之后再预订或释放其他座位，都不会改变已经预订座位的时间开销。

**示例 1：**

**输入：**  
 \["BusBooking", "toggle", "toggle", "getTotalTime", "getMinTime", "toggle", "toggle", "getTotalTime", "getMinTime"\]  
 \[\[20\], \["B3"\], \["A3"\], \[\], \[\], \["C3"\], \["D3"\], \[\], \[\]\]

**输出：**  
 \[null, null, null, 4, 2, null, null, 8, 4\]

**解释：**

BusBooking busBooking = new BusBooking(20); // 初始有 20 排空座位  
 busBooking.toggle("B3"); // 预订 `"B3"`。这是一个中间座位，需要 1 秒。当前总时间为 1。  
 busBooking.toggle("A3"); // 预订 `"A3"`。这是一个靠窗座位，其相邻的中间座位 `"B3"` 已经被预订，因此需要 3 秒。当前总时间为 `1 + 3 = 4`。  
 busBooking.getTotalTime(); // 返回 4，因为按照 toggle 的调用顺序，`"B3"` 需要 1 秒，`"A3"` 需要 3 秒。  
 busBooking.getMinTime(); // 返回 2。如果先预订 `"A3"`，再预订 `"B3"`，就可以避免额外延迟，因此预订两个座位共需要 2 秒。  
 busBooking.toggle("C3"); // 预订 `"C3"`。这是一个中间座位，需要 1 秒。当前总时间为 `4 + 1 = 5`。  
 busBooking.toggle("D3"); // 预订 `"D3"`。这是一个靠窗座位，其相邻的中间座位 `"C3"` 已经被预订，因此需要 3 秒。当前总时间为 `5 + 3 = 8`。  
 busBooking.getTotalTime(); // 返回 8，因为按照 toggle 的调用顺序，各座位的时间开销依次为 1、3、1、3。  
 busBooking.getMinTime(); // 返回 4。按照最优预订顺序，不会产生任何额外延迟，因此预订 4 个座位需要 `4 * 1 = 4` 秒。

**示例 2：**

**输入：**  
 \["BusBooking", "toggle", "toggle", "getTotalTime", "toggle", "toggle", "toggle", "getTotalTime", "getMinTime"\]  
 \[\[10\], \["C7"\], \["D7"\], \[\], \["D7"\], \["C7"\], \["D7"\], \[\], \[\]\]

**输出：**  
 \[null, null, null, 4, null, null, null, 1, 1\]

**解释：**

BusBooking busBooking = new BusBooking(10); // 初始有 10 排空座位  
 busBooking.toggle("C7"); // 预订 `"C7"`。这是一个中间座位，需要 1 秒。当前总时间为 1。  
 busBooking.toggle("D7"); // 预订 `"D7"`。这是一个靠窗座位，其相邻的中间座位 `"C7"` 已经被预订，因此需要 3 秒。当前总时间为 `1 + 3 = 4`。  
 busBooking.getTotalTime(); // 返回 4，因为按照 toggle 的调用顺序，`"C7"` 需要 1 秒，`"D7"` 需要 3 秒。  
 busBooking.toggle("D7"); // `"D7"` 已经被预订，因此将其释放。这会移除它对应的 3 秒时间开销。当前总时间为 `4 - 3 = 1`。  
 busBooking.toggle("C7"); // `"C7"` 已经被预订，因此将其释放。这会移除它对应的 1 秒时间开销。当前总时间为 `1 - 1 = 0`，此时第 7 排为空。  
 busBooking.toggle("D7"); // 再次预订 `"D7"`。这是一个靠窗座位，这次其相邻的中间座位 `"C7"` 尚未被预订，因此只需要 1 秒。当前总时间为 `0 + 1 = 1`。  
 busBooking.getTotalTime(); // 返回 1，因为当前只有 `"D7"` 被预订，并且这次预订的时间开销为 1 秒。  
 busBooking.getMinTime(); // 返回 1。按照最优预订顺序，当前唯一一个已预订座位需要 `1 * 1 = 1` 秒。

**提示：**

- `1 <= n <= 105`
- `seat[0]` 是 `'A'`、`'B'`、`'C'`、`'D'` 之一。
- `seat` 中剩余字符组成一个整数 `row`，满足 `1 <= row <= n`。
- 对 `toggle`、`getTotalTime` 和 `getMinTime` 的调用总次数不超过 `105`。

## English Statement

You are asked to design a seat booking system for a bus.

The bus has `n` rows. Each row has four seats labeled `"A"`, `"B"`, `"C"`, and `"D"`.

Seats `"A"` and `"D"` are **window** seats; seats `"B"` and `"C"` are **middle** seats. In each row, seat `"A"` is **adjacent** to seat `"B"`, and seat `"D"` is **adjacent** to seat `"C"`.

Booking rules:

- Booking a **middle** seat (`"B"` or `"C"`) always takes 1 second.
- Booking a **window** seat (`"A"` or `"D"`) takes 1 second if its **adjacent middle** seat is **not** booked, or 3 seconds (an extra delay of 2 seconds) if its **adjacent middle** seat is **already** booked.

A seat is identified by a string such as `"A1"` or `"D20"` (one letter from `A` to `D` followed by its row number).

Implement the `BusBooking` class:

- `BusBooking(int n)`: Initializes the system with `n` **empty** rows.
- `void toggle(string seat)`: Books `seat` if it is free, or frees it if it is already booked.
- `int getTotalTime()`: Returns the total time (in seconds) taken to book all **currently** booked seats, where the seats are booked in the order their `toggle` calls were made. If no seats are currently booked, return 0.
- `int getMinTime()`: Returns the **smallest** possible total time (in seconds) to book all **currently** booked seats, over every possible order of booking them. If no seats are currently booked, return 0.

**Note**: The time cost of a seat is fixed at the moment it is booked, based on the seats booked at that time. Booking or freeing other seats afterward does not change the cost of a seat that is already booked.

**Example 1:**

**Input:**  
 \["BusBooking", "toggle", "toggle", "getTotalTime", "getMinTime", "toggle", "toggle", "getTotalTime", "getMinTime"\]  
 \[\[20\], \["B3"\], \["A3"\], \[\], \[\], \["C3"\], \["D3"\], \[\], \[\]\]

**Output:**  
 \[null, null, null, 4, 2, null, null, 8, 4\]

**Explanation**

BusBooking busBooking = new BusBooking(20); // start with 20 empty rows  
 busBooking.toggle("B3"); // book `"B3"`, a middle seat, which costs 1 second. Total time is now 1.  
 busBooking.toggle("A3"); // book `"A3"`, a window seat. Its adjacent middle `"B3"` is already booked, so it costs 3 seconds. Total time is now `1 + 3 = 4`.  
 busBooking.getTotalTime(); // return 4, since in toggle order `"B3"` costs 1 and `"A3"` costs 3.  
 busBooking.getMinTime(); // return 2. Booking `"A3"` before `"B3"` avoids the delay, so 2 seats takes 2 second to book.  
 busBooking.toggle("C3"); // book `"C3"`, a middle seat, which costs 1 second. Total time is now `1 + 4 = 5`.  
 busBooking.toggle("D3"); // book `"D3"`, a window seat. Its adjacent middle `"C3"` is already booked, so it costs 3 seconds. Total time is now `5 + 3 = 8`.  
 busBooking.getTotalTime(); // return 8, since in toggle order the seat costs are 1, 3, 1, 3.  
 busBooking.getMinTime(); // return 4. With the best possible booking order, no delay is added, so the 4 booked seats take `4 * 1 = 4` seconds.

**Example 2:**

**Input:**  
 \["BusBooking", "toggle", "toggle", "getTotalTime", "toggle", "toggle", "toggle", "getTotalTime", "getMinTime"\]  
 \[\[10\], \["C7"\], \["D7"\], \[\], \["D7"\], \["C7"\], \["D7"\], \[\], \[\]\]

**Output:**  
 \[null, null, null, 4, null, null, null, 1, 1\]

**Explanation**

BusBooking busBooking = new BusBooking(10); // start with 10 empty rows  
 busBooking.toggle("C7"); // book `"C7"`, a middle seat, which costs 1 second. Total time is now 1.  
 busBooking.toggle("D7"); // book `"D7"`, a window seat. Its adjacent middle `"C7"` is already booked, so it costs 3 seconds. Total time is now `1 + 3 = 4`.  
 busBooking.getTotalTime(); // return 4, since in toggle order `"C7"` costs 1 and `"D7"` costs 3.  
 busBooking.toggle("D7"); // `"D7"` is already booked, so free it. This removes its cost of 3. Total time is now `4 - 3 = 1`.  
 busBooking.toggle("C7"); // `"C7"` is already booked, so free it. This removes its cost of 1. Total time is now `1 - 1 = 0`, and row 7 is empty.  
 busBooking.toggle("D7"); // book `"D7"` again, a window seat. Its adjacent middle `"C7"` is not booked this time, so it costs only 1 second. Total time is now `0 + 1 = 1`.  
 busBooking.getTotalTime(); // return 1, since only `"D7"` is booked and it cost 1 this time.  
 busBooking.getMinTime(); // return 1. With the best possible booking order, the 1 booked seat takes `1 * 1 = 1` second.

**Constraints:**

- `1 <= n <= 105`​​​​​​​
- `seat[0]` is one of `'A'`, `'B'`, `'C'`, `'D'`.
- The remaining characters of `seat` form an integer `row` with `1 <= row <= n`.
- The total number of calls to `toggle`, `getTotalTime`, and `getMinTime` does not exceed `105`.

## Hints

- Store whether each seat is booked and the cost recorded when it was booked. Maintain the total recorded cost and the number of booked seats.
- When booking a seat, calculate and store its cost using the current state. When freeing it, subtract its stored cost without changing any other seat's cost.
- For the minimum possible time, book all selected window seats before all selected middle seats. Every selected seat then takes exactly 1 second.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class BusBooking:

    def __init__(self, n: int):
        

    def toggle(self, seat: str) -> None:
        

    def getTotalTime(self) -> int:
        

    def getMinTime(self) -> int:
        


# Your BusBooking object will be instantiated and called as such:
# obj = BusBooking(n)
# obj.toggle(seat)
# param_2 = obj.getTotalTime()
# param_3 = obj.getMinTime()
```

## C++ Starter Code

```cpp
class BusBooking {
public:
    BusBooking(int n) {
        
    }
    
    void toggle(string seat) {
        
    }
    
    int getTotalTime() {
        
    }
    
    int getMinTime() {
        
    }
};

/**
 * Your BusBooking object will be instantiated and called as such:
 * BusBooking* obj = new BusBooking(n);
 * obj->toggle(seat);
 * int param_2 = obj->getTotalTime();
 * int param_3 = obj->getMinTime();
 */
```
