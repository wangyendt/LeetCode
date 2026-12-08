---
id: "3829"
slug: "design-ride-sharing-system"
difficulty: "Medium"
category: "Algorithms"
tags: ["design","queue","hash-table","data-stream"]
ac_rate: 67.42163138027244
likes: 5
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/design-ride-sharing-system/"
leetcode_com_url: "https://leetcode.com/problems/design-ride-sharing-system/"
---

# 3829. 设计共享出行系统 / Design Ride Sharing System

## 中文题目

现在需要设计一个共享出行系统管理乘客的叫车请求和司机的空闲状态。乘客发出叫车请求，司机在系统中陆续变为可用状态。系统需要按照乘客和司机到达的顺序进行匹配。

实现 `RideSharingSystem` 类：

- `RideSharingSystem()` 初始化系统。
- `void addRider(int riderId)` 添加一个新的乘客，其 ID 为 `riderId`。
- `void addDriver(int driverId)` 添加一个新的司机，其 ID 为 `driverId`。
- `int[] matchDriverWithRider()` 匹配**最早到达的**空闲司机和**最早等待的**乘客，并将这两者从系统中移除。返回一个大小为 2 的整数数组，`result = [driverId, riderId]`，表示匹配成功。如果没有可用的匹配，返回 `[-1, -1]`。
- `void cancelRider(int riderId)` 取消指定 `riderId` 的乘客的叫车请求，**前提是该乘客存在**并且**尚未被匹配**。

**示例 1：**

**输入：**  
 \["RideSharingSystem", "addRider", "addDriver", "addRider", "matchDriverWithRider", "addDriver", "cancelRider", "matchDriverWithRider", "matchDriverWithRider"\]  
 \[\[\], \[3\], \[2\], \[1\], \[\], \[5\], \[3\], \[\], \[\]\]

**输出：**  
 \[null, null, null, null, \[2, 3\], null, null, \[5, 1\], \[-1, -1\]\]

**解释：**

RideSharingSystem rideSharingSystem = new RideSharingSystem(); // 初始化系统  
 rideSharingSystem.addRider(3); // 乘客 3 加入队列  
 rideSharingSystem.addDriver(2); // 司机 2 加入队列  
 rideSharingSystem.addRider(1); // 乘客 1 加入队列  
 rideSharingSystem.matchDriverWithRider(); // 返回 \[2, 3\]  
 rideSharingSystem.addDriver(5); // 司机 5 变为可用  
 rideSharingSystem.cancelRider(3); // 乘客 3 已被匹配，取消操作无效  
 rideSharingSystem.matchDriverWithRider(); // 返回 \[5, 1\]  
 rideSharingSystem.matchDriverWithRider(); // 返回 \[-1, -1\]

**示例 2：**

**输入：**  
 \["RideSharingSystem", "addRider", "addDriver", "addDriver", "matchDriverWithRider", "addRider", "cancelRider", "matchDriverWithRider"\]  
 \[\[\], \[8\], \[8\], \[6\], \[\], \[2\], \[2\], \[\]\]

**输出：**  
 \[null, null, null, null, \[8, 8\], null, null, \[-1, -1\]\]

**解释：**

RideSharingSystem rideSharingSystem = new RideSharingSystem(); // 初始化系统  
 rideSharingSystem.addRider(8); // 乘客 8 加入队列  
 rideSharingSystem.addDriver(8); // 司机 8 加入队列  
 rideSharingSystem.addDriver(6); // 司机 6 加入队列  
 rideSharingSystem.matchDriverWithRider(); // 返回 \[8, 8\]  
 rideSharingSystem.addRider(2); // 乘客 2 加入队列  
 rideSharingSystem.cancelRider(2); // 乘客 2 取消  
 rideSharingSystem.matchDriverWithRider(); // 返回 \[-1, -1\]

**提示：**

- `1 <= riderId, driverId <= 1000`
- 每个 `riderId` 在乘客中是**唯一**的，且最多被添加**一次**。
- 每个 `driverId` 在司机中是**唯一**的，且最多被添加**一次**。
- 最多会调用 1000 次 `addRider`、`addDriver`、`matchDriverWithRider` 和 `cancelRider`。

## English Statement

A ride sharing system manages ride requests from riders and availability from drivers. Riders request rides, and drivers become available over time. The system should match riders and drivers in the order they arrive.

Implement the `RideSharingSystem` class:

- `RideSharingSystem()` Initializes the system.
- `void addRider(int riderId)` Adds a new rider with the given `riderId`.
- `void addDriver(int driverId)` Adds a new driver with the given `driverId`.
- `int[] matchDriverWithRider()` Matches the **earliest** available driver with the **earliest** waiting rider and removes both of them from the system. Returns an integer array of size 2 where `result = [driverId, riderId]` if a match is made. If no match is available, returns `[-1, -1]`.
- `void cancelRider(int riderId)` Cancels the ride request of the rider with the given `riderId` **if the rider exists** and has **not** yet been matched.

**Example 1:**

**Input:**  
 \["RideSharingSystem", "addRider", "addDriver", "addRider", "matchDriverWithRider", "addDriver", "cancelRider", "matchDriverWithRider", "matchDriverWithRider"\]  
 \[\[\], \[3\], \[2\], \[1\], \[\], \[5\], \[3\], \[\], \[\]\]

**Output:**  
 \[null, null, null, null, \[2, 3\], null, null, \[5, 1\], \[-1, -1\]\]

**Explanation**

RideSharingSystem rideSharingSystem = new RideSharingSystem(); // Initializes the system  
 rideSharingSystem.addRider(3); // rider 3 joins the queue  
 rideSharingSystem.addDriver(2); // driver 2 joins the queue  
 rideSharingSystem.addRider(1); // rider 1 joins the queue  
 rideSharingSystem.matchDriverWithRider(); // returns \[2, 3\]  
 rideSharingSystem.addDriver(5); // driver 5 becomes available  
 rideSharingSystem.cancelRider(3); // rider 3 is already matched, cancel has no effect  
 rideSharingSystem.matchDriverWithRider(); // returns \[5, 1\]  
 rideSharingSystem.matchDriverWithRider(); // returns \[-1, -1\]

**Example 2:**

**Input:**  
 \["RideSharingSystem", "addRider", "addDriver", "addDriver", "matchDriverWithRider", "addRider", "cancelRider", "matchDriverWithRider"\]  
 \[\[\], \[8\], \[8\], \[6\], \[\], \[2\], \[2\], \[\]\]

**Output:**  
 \[null, null, null, null, \[8, 8\], null, null, \[-1, -1\]\]

**Explanation**

RideSharingSystem rideSharingSystem = new RideSharingSystem(); // Initializes the system  
 rideSharingSystem.addRider(8); // rider 8 joins the queue  
 rideSharingSystem.addDriver(8); // driver 8 joins the queue  
 rideSharingSystem.addDriver(6); // driver 6 joins the queue  
 rideSharingSystem.matchDriverWithRider(); // returns \[8, 8\]  
 rideSharingSystem.addRider(2); // rider 2 joins the queue  
 rideSharingSystem.cancelRider(2); // rider 2 cancels  
 rideSharingSystem.matchDriverWithRider(); // returns \[-1, -1\]

**Constraints:**

- `1 <= riderId, driverId <= 1000`
- Each `riderId` is **unique** among riders and is added at most **once**.
- Each `driverId` is **unique** among drivers and is added at most **once**.
- At most 1000 calls will be made in **total** to `addRider`​​​​​​​, `addDriver`, `matchDriverWithRider`, and `cancelRider`.

## Hints

- Use queues to preserve FIFO order for riders and drivers.
- Track waiting riders with a structure that supports efficient removal on cancel (for example, a list plus a map).
- Before matching, skip or remove canceled riders to ensure the earliest valid rider is paired with the earliest driver.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class RideSharingSystem:

    def __init__(self):
        

    def addRider(self, riderId: int) -> None:
        

    def addDriver(self, driverId: int) -> None:
        

    def matchDriverWithRider(self) -> List[int]:
        

    def cancelRider(self, riderId: int) -> None:
        


# Your RideSharingSystem object will be instantiated and called as such:
# obj = RideSharingSystem()
# obj.addRider(riderId)
# obj.addDriver(driverId)
# param_3 = obj.matchDriverWithRider()
# obj.cancelRider(riderId)
```

## C++ Starter Code

```cpp
class RideSharingSystem {
public:
    RideSharingSystem() {
        
    }
    
    void addRider(int riderId) {
        
    }
    
    void addDriver(int driverId) {
        
    }
    
    vector<int> matchDriverWithRider() {
        
    }
    
    void cancelRider(int riderId) {
        
    }
};

/**
 * Your RideSharingSystem object will be instantiated and called as such:
 * RideSharingSystem* obj = new RideSharingSystem();
 * obj->addRider(riderId);
 * obj->addDriver(driverId);
 * vector<int> param_3 = obj->matchDriverWithRider();
 * obj->cancelRider(riderId);
 */
```
