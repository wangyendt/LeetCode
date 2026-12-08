---
id: "3508"
slug: "implement-router"
difficulty: "Medium"
category: "Algorithms"
tags: ["design","queue","array","hash-table","binary-search","ordered-set"]
ac_rate: 38.974029549417274
likes: 40
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/implement-router/"
leetcode_com_url: "https://leetcode.com/problems/implement-router/"
---

# 3508. 设计路由器 / Implement Router

## 中文题目

请你设计一个数据结构来高效管理网络路由器中的数据包。每个数据包包含以下属性：

- `source`：生成该数据包的机器的唯一标识符。
- `destination`：目标机器的唯一标识符。
- `timestamp`：该数据包到达路由器的时间戳。

实现 `Router` 类：

`Router(int memoryLimit)`：初始化路由器对象，并设置固定的内存限制。

- `memoryLimit` 是路由器在任意时间点可以存储的 **最大** 数据包数量。
- 如果添加一个新数据包会超过这个限制，则必须移除 **最旧的** 数据包以腾出空间。

`bool addPacket(int source, int destination, int timestamp)`：将具有给定属性的数据包添加到路由器。

- 如果路由器中已经存在一个具有相同 `source`、`destination` 和 `timestamp` 的数据包，则视为重复数据包。
- 如果数据包成功添加（即不是重复数据包），返回 `true`；否则返回 `false`。

`int[] forwardPacket()`：以 FIFO（先进先出）顺序转发下一个数据包。

- 从存储中移除该数据包。
- 以数组 `[source, destination, timestamp]` 的形式返回该数据包。
- 如果没有数据包可以转发，则返回空数组。

`int getCount(int destination, int startTime, int endTime)`：

- 返回当前存储在路由器中（即尚未转发）的，且目标地址为指定 `destination` 且时间戳在范围 `[startTime, endTime]`（包括两端）内的数据包数量。

**注意**：对于 `addPacket` 的查询会按照 `timestamp` 的非递减顺序进行。

**示例 1：**

**输入：**  
 \["Router", "addPacket", "addPacket", "addPacket", "addPacket", "addPacket", "forwardPacket", "addPacket", "getCount"\]  
 \[\[3\], \[1, 4, 90\], \[2, 5, 90\], \[1, 4, 90\], \[3, 5, 95\], \[4, 5, 105\], \[\], \[5, 2, 110\], \[5, 100, 110\]\]

**输出：**  
 \[null, true, true, false, true, true, \[2, 5, 90\], true, 1\]

**解释：**

`Router router = new Router(3);` // 初始化路由器，内存限制为 3。  
 `router.addPacket(1, 4, 90);` // 数据包被添加，返回 True。  
 `router.addPacket(2, 5, 90);` // 数据包被添加，返回 True。  
 `router.addPacket(1, 4, 90);` // 这是一个重复数据包，返回 False。  
 `router.addPacket(3, 5, 95);` // 数据包被添加，返回 True。  
 `router.addPacket(4, 5, 105);` // 数据包被添加，`[1, 4, 90]` 被移除，因为数据包数量超过限制，返回 True。  
 `router.forwardPacket();` // 转发数据包 `[2, 5, 90]` 并将其从路由器中移除。  
 `router.addPacket(5, 2, 110);` // 数据包被添加，返回 True。  
 `router.getCount(5, 100, 110);` // 唯一目标地址为 5 且时间在 `[100, 110]` 范围内的数据包是 `[4, 5, 105]`，返回 1。

**示例 2：**

**输入：**  
 \["Router", "addPacket", "forwardPacket", "forwardPacket"\]  
 \[\[2\], \[7, 4, 90\], \[\], \[\]\]

**输出：**  
 \[null, true, \[7, 4, 90\], \[\]\]

**解释：**

`Router router = new Router(2);` // 初始化路由器，内存限制为 2。  
 `router.addPacket(7, 4, 90);` // 返回 True。  
 `router.forwardPacket();` // 返回 `[7, 4, 90]`。  
 `router.forwardPacket();` // 没有数据包可以转发，返回 `[]`。

**提示：**

- `2 <= memoryLimit <= 105`
- `1 <= source, destination <= 2 * 105`
- `1 <= timestamp <= 109`
- `1 <= startTime <= endTime <= 109`
- `addPacket`、`forwardPacket` 和 `getCount` 方法的总调用次数最多为 `105`。
- 对于 `addPacket` 的查询，`timestamp` 按非递减顺序给出。

## English Statement

Design a data structure that can efficiently manage data packets in a network router. Each data packet consists of the following attributes:

- `source`: A unique identifier for the machine that generated the packet.
- `destination`: A unique identifier for the target machine.
- `timestamp`: The time at which the packet arrived at the router.

Implement the `Router` class:

`Router(int memoryLimit)`: Initializes the Router object with a fixed memory limit.

- `memoryLimit` is the **maximum** number of packets the router can store at any given time.
- If adding a new packet would exceed this limit, the **oldest** packet must be removed to free up space.

`bool addPacket(int source, int destination, int timestamp)`: Adds a packet with the given attributes to the router.

- A packet is considered a duplicate if another packet with the same `source`, `destination`, and `timestamp` already exists in the router.
- Return `true` if the packet is successfully added (i.e., it is not a duplicate); otherwise return `false`.

`int[] forwardPacket()`: Forwards the next packet in FIFO (First In First Out) order.

- Remove the packet from storage.
- Return the packet as an array `[source, destination, timestamp]`.
- If there are no packets to forward, return an empty array.

`int getCount(int destination, int startTime, int endTime)`:

- Returns the number of packets currently stored in the router (i.e., not yet forwarded) that have the specified destination and have timestamps in the inclusive range `[startTime, endTime]`.

**Note** that queries for `addPacket` will be made in non-decreasing order of `timestamp`.

**Example 1:**

**Input:**  
 \["Router", "addPacket", "addPacket", "addPacket", "addPacket", "addPacket", "forwardPacket", "addPacket", "getCount"\]  
 \[\[3\], \[1, 4, 90\], \[2, 5, 90\], \[1, 4, 90\], \[3, 5, 95\], \[4, 5, 105\], \[\], \[5, 2, 110\], \[5, 100, 110\]\]

**Output:**  
 \[null, true, true, false, true, true, \[2, 5, 90\], true, 1\]

**Explanation**

Router router = new Router(3); // Initialize Router with memoryLimit of 3.  
 router.addPacket(1, 4, 90); // Packet is added. Return True.  
 router.addPacket(2, 5, 90); // Packet is added. Return True.  
 router.addPacket(1, 4, 90); // This is a duplicate packet. Return False.  
 router.addPacket(3, 5, 95); // Packet is added. Return True  
 router.addPacket(4, 5, 105); // Packet is added, `[1, 4, 90]` is removed as number of packets exceeds memoryLimit. Return True.  
 router.forwardPacket(); // Return `[2, 5, 90]` and remove it from router.  
 router.addPacket(5, 2, 110); // Packet is added. Return True.  
 router.getCount(5, 100, 110); // The only packet with destination 5 and timestamp in the inclusive range `[100, 110]` is `[4, 5, 105]`. Return 1.

**Example 2:**

**Input:**  
 \["Router", "addPacket", "forwardPacket", "forwardPacket"\]  
 \[\[2\], \[7, 4, 90\], \[\], \[\]\]

**Output:**  
 \[null, true, \[7, 4, 90\], \[\]\]

**Explanation**

Router router = new Router(2); // Initialize `Router` with `memoryLimit` of 2.  
 router.addPacket(7, 4, 90); // Return True.  
 router.forwardPacket(); // Return `[7, 4, 90]`.  
 router.forwardPacket(); // There are no packets left, return `[]`.

**Constraints:**

- `2 <= memoryLimit <= 105`
- `1 <= source, destination <= 2 * 105`
- `1 <= timestamp <= 109`
- `1 <= startTime <= endTime <= 109`
- At most `105` calls will be made to `addPacket`, `forwardPacket`, and `getCount` methods altogether.
- queries for `addPacket` will be made in non-decreasing order of `timestamp`.

## Hints

- A deque can simulate the adding and forwarding of packets efficiently.
- Use binary search for counting packets within a timestamp range.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Router:

    def __init__(self, memoryLimit: int):
        

    def addPacket(self, source: int, destination: int, timestamp: int) -> bool:
        

    def forwardPacket(self) -> List[int]:
        

    def getCount(self, destination: int, startTime: int, endTime: int) -> int:
        


# Your Router object will be instantiated and called as such:
# obj = Router(memoryLimit)
# param_1 = obj.addPacket(source,destination,timestamp)
# param_2 = obj.forwardPacket()
# param_3 = obj.getCount(destination,startTime,endTime)
```

## C++ Starter Code

```cpp
class Router {
public:
    Router(int memoryLimit) {
        
    }
    
    bool addPacket(int source, int destination, int timestamp) {
        
    }
    
    vector<int> forwardPacket() {
        
    }
    
    int getCount(int destination, int startTime, int endTime) {
        
    }
};

/**
 * Your Router object will be instantiated and called as such:
 * Router* obj = new Router(memoryLimit);
 * bool param_1 = obj->addPacket(source,destination,timestamp);
 * vector<int> param_2 = obj->forwardPacket();
 * int param_3 = obj->getCount(destination,startTime,endTime);
 */
```
