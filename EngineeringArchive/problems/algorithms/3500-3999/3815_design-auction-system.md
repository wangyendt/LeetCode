---
id: "3815"
slug: "design-auction-system"
difficulty: "Medium"
category: "Algorithms"
tags: []
ac_rate: 44.597989949748744
likes: 6
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/design-auction-system/"
leetcode_com_url: "https://leetcode.com/problems/design-auction-system/"
---

# 3815. 设计拍卖系统 / Design Auction System

## 中文题目

请你设计一个拍卖系统，该系统可以实时管理来自多个用户的出价。

每个出价都与一个 `userId`（用户 ID）、一个 `itemId`（商品 ID）和一个 `bidAmount`（出价金额）相关联。

实现 `AuctionSystem` 类：

- `AuctionSystem()`: 初始化 `AuctionSystem` 对象。
- `void addBid(int userId, int itemId, int bidAmount)`: 为 `itemId` 添加 `userId` 的一条新的出价，金额为 `bidAmount`。如果同一个 `userId` 已经对 `itemId` 出过价，则 **用新的 `bidAmount` 替换** 原有出价。
- `void updateBid(int userId, int itemId, int newAmount)`: 将 `userId` 对 `itemId` 的已有出价更新为 `newAmount`。题目数据 **保证** 此出价 **一定存在**。
- `void removeBid(int userId, int itemId)`: 移除 `userId` 对 `itemId` 的出价。题目数据 **保证** 此出价 **一定存在**。
- `int getHighestBidder(int itemId)`: 返回对 `itemId` 出价最高的用户 `userId`。如果有多个用户的出价 **相同且最高**，返回 `userId` 较大的用户。如果该商品没有任何出价，则返回 -1。

**示例 1：**

**输入:**  
 \["AuctionSystem", "addBid", "addBid", "getHighestBidder", "updateBid", "getHighestBidder", "removeBid", "getHighestBidder", "getHighestBidder"\]  
 \[\[\], \[1, 7, 5\], \[2, 7, 6\], \[7\], \[1, 7, 8\], \[7\], \[2, 7\], \[7\], \[3\]\]

**输出:**  
 \[null, null, null, 2, null, 1, null, 1, -1\]

**解释:**

```
AuctionSystem auctionSystem = new AuctionSystem(); // 初始化拍卖系统
auctionSystem.addBid(1, 7, 5); // 用户 1 对商品 7 出价 5
auctionSystem.addBid(2, 7, 6); // 用户 2 对商品 7 出价 6
auctionSystem.getHighestBidder(7); // 返回 2，因为用户 2 的出价最高
auctionSystem.updateBid(1, 7, 8); // 用户 1 更新对商品 7 的出价为 8
auctionSystem.getHighestBidder(7); // 返回 1，因为用户 1 的出价现在最高
auctionSystem.removeBid(2, 7); // 移除用户 2 对商品 7 的出价
auctionSystem.getHighestBidder(7); // 返回 1，因为用户 1 是当前最高出价者
auctionSystem.getHighestBidder(3); // 返回 -1，因为商品 3 没有任何出价
```

**提示：**

- `1 <= userId, itemId <= 5 * 104`
- `1 <= bidAmount, newAmount <= 109`
- 最多调用 `5 * 104` 次 `addBid`、`updateBid`、`removeBid` 和 `getHighestBidder`。
- 输入保证，对于 `updateBid` 和 `removeBid` 操作，给定的 `userId` 和 `itemId` 的出价一定有效。

## English Statement

You are asked to design an auction system that manages bids from multiple users in real time.

Each bid is associated with a `userId`, an `itemId`, and a `bidAmount`.

Implement the `AuctionSystem` class:​​​​​​​

- `AuctionSystem()`: Initializes the `AuctionSystem` object.
- `void addBid(int userId, int itemId, int bidAmount)`: Adds a new bid for `itemId` by `userId` with `bidAmount`. If the same `userId` **already** has a bid on `itemId`, **replace** it with the new `bidAmount`.
- `void updateBid(int userId, int itemId, int newAmount)`: Updates the existing bid of `userId` for `itemId` to `newAmount`. It is **guaranteed** that this bid *exists*.
- `void removeBid(int userId, int itemId)`: Removes the bid of `userId` for `itemId`. It is **guaranteed** that this bid *exists*.
- `int getHighestBidder(int itemId)`: Returns the `userId` of the **highest** bidder for `itemId`. If multiple users have the **same highest** `bidAmount`, return the user with the **highest** `userId`. If no bids exist for the item, return -1.

**Example 1:**

**Input:**  
 \["AuctionSystem", "addBid", "addBid", "getHighestBidder", "updateBid", "getHighestBidder", "removeBid", "getHighestBidder", "getHighestBidder"\]  
 \[\[\], \[1, 7, 5\], \[2, 7, 6\], \[7\], \[1, 7, 8\], \[7\], \[2, 7\], \[7\], \[3\]\]

**Output:**  
 \[null, null, null, 2, null, 1, null, 1, -1\]

**Explanation**

AuctionSystem auctionSystem = new AuctionSystem(); // Initialize the Auction system  
 auctionSystem.addBid(1, 7, 5); // User 1 bids 5 on item 7  
 auctionSystem.addBid(2, 7, 6); // User 2 bids 6 on item 7  
 auctionSystem.getHighestBidder(7); // return 2 as User 2 has the highest bid  
 auctionSystem.updateBid(1, 7, 8); // User 1 updates bid to 8 on item 7  
 auctionSystem.getHighestBidder(7); // return 1 as User 1 now has the highest bid  
 auctionSystem.removeBid(2, 7); // Remove User 2's bid on item 7  
 auctionSystem.getHighestBidder(7); // return 1 as User 1 is the current highest bidder  
 auctionSystem.getHighestBidder(3); // return -1 as no bids exist for item 3

**Constraints:**

- `1 <= userId, itemId <= 5 * 104`
- `1 <= bidAmount, newAmount <= 109`
- At most `5 * 104` total calls to `addBid`, `updateBid`, `removeBid`, and `getHighestBidder`.
- The input is generated such that for `updateBid` and `removeBid`, the bid from the given `userId` for the given `itemId` will be valid.

## Hints

- Maintain a map from `itemId` to its active bids.
- For each item, use a data structure ordered by `(bidAmount, userId)` to get the highest bidder efficiently.
- On `addBid` or `updateBid`, remove the old entry (if any) and insert the new one.
- On `removeBid`, delete the corresponding entry; return the top element for `getHighestBidder`.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class AuctionSystem:

    def __init__(self):
        

    def addBid(self, userId: int, itemId: int, bidAmount: int) -> None:
        

    def updateBid(self, userId: int, itemId: int, newAmount: int) -> None:
        

    def removeBid(self, userId: int, itemId: int) -> None:
        

    def getHighestBidder(self, itemId: int) -> int:
        


# Your AuctionSystem object will be instantiated and called as such:
# obj = AuctionSystem()
# obj.addBid(userId,itemId,bidAmount)
# obj.updateBid(userId,itemId,newAmount)
# obj.removeBid(userId,itemId)
# param_4 = obj.getHighestBidder(itemId)
```

## C++ Starter Code

```cpp
class AuctionSystem {
public:
    AuctionSystem() {
        
    }
    
    void addBid(int userId, int itemId, int bidAmount) {
        
    }
    
    void updateBid(int userId, int itemId, int newAmount) {
        
    }
    
    void removeBid(int userId, int itemId) {
        
    }
    
    int getHighestBidder(int itemId) {
        
    }
};

/**
 * Your AuctionSystem object will be instantiated and called as such:
 * AuctionSystem* obj = new AuctionSystem();
 * obj->addBid(userId,itemId,bidAmount);
 * obj->updateBid(userId,itemId,newAmount);
 * obj->removeBid(userId,itemId);
 * int param_4 = obj->getHighestBidder(itemId);
 */
```
