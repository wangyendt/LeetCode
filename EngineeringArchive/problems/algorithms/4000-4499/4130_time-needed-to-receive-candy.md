---
id: "4130"
slug: "time-needed-to-receive-candy"
difficulty: "Medium"
category: "Algorithms"
tags: []
ac_rate: 45.00918554807104
likes: 0
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/time-needed-to-receive-candy/"
leetcode_com_url: "https://leetcode.com/problems/time-needed-to-receive-candy/"
---

# 4130. 获得糖果需要的时间 / Time Needed to Receive Candy

## 中文题目

给你两个整数 `numAdults` 和 `numChildren`。

一家糖果店有两个队列。成人队列里有 `numAdults` 个成人，而儿童队列里有 `numChildren` 个儿童，后面还跟着一个名叫 Bob 的孩子，总共有 `numChildren + 1` 个儿童。

每过 5 分钟（从时间 0 开始），糖果店会打开一袋装有 12 颗糖果的袋子，并立即将它们分发给队列最前面的人，每人分得一颗糖。每个人在收到糖果后会离开队列。

每袋糖果的分配规则如下：

- 8 颗糖果分给儿童队列，4 颗糖果分给成人队列。
- 如果任一队列的人数少于其分配的份额，多余的糖果将分配给另一个队列。

每个人在领到一颗糖果后离开队列。两条队列都为空后剩下的糖果则不再使用。

返回 Bob 收到糖果的时间（以分钟为单位）。

**示例 1:**

**输入：**numAdults = 9, numChildren = 15

**输出：**5

**解释：**

- 在 `time = 0` 时，第一袋糖果分发给了 4 个成人和 8 个儿童。
- 分发后，成人队列中还剩 5 个成人，儿童队列中在 Bob 之前还剩 7 个儿童，这使得他成为儿童队列中的第 8 个儿童。
- 在 `time = 5` 时，第二袋糖果被打开，Bob 收到了一颗糖果。因此，答案是 5。

**示例 2:**

**输入：**numAdults = 6, numChildren = 16

**输出：**5

**解释：**

- 在 `time = 0` 时，第一袋糖果分发给了 4 个成人和 8 个儿童。
- 分发后，成人队列中还剩 2 个成人，儿童队列中在 Bob 之前还剩 8 个儿童，这使得他成为儿童队列中的第 9 个儿童。
- 在 `time = 5` 时，第二袋糖果被打开。剩余的 2 个成人收到了糖果，留下 10 颗糖果分给儿童队列。因为 Bob 是队列中的第 9 个儿童，所以他收到了一颗糖果。因此，答案是 5。

**示例 3：**

**输入：**numAdults = 7, numChildren = 3

**输出：**0

**解释：**

- 在 `time = 0` 时，第一袋糖果被打开。共有 7 个成人和 4 个儿童（包括 Bob），总共 11 个人。
- 儿童队列用掉了8颗糖果中的4颗。剩余未使用的4颗糖果转给成人队列，使成人队列共有8颗糖果，足够分给全部7位成人。
- 每个人都领到了一颗糖果，包括Bob。因此，答案是0。

**提示:**

- `0 <= numAdults, numChildren <= 100`

## English Statement

You are given two integers, `numAdults` and `numChildren`.

A candy store has two queues. The adults' queue holds `numAdults` adults, while the children's queue holds `numChildren` children followed by another child named Bob, for a total of `numChildren + 1` children.

Every **5 minutes**, starting at time 0, the store opens a bag of 12 candies and **immediately** hands them out, one candy per person, to the people at the **front** of the queues.

The candies in each bag are split as follows:

- 8 candies go to the children's queue and 4 go to the adults' queue.
- If either queue has **fewer** people than its share, its **unused** candies go to the other queue.

Each person leaves the queue after receiving a candy. Any candies left after both queues are empty remain **unused**.

Return the time, in minutes, at which Bob receives his candy.

**Example 1:**

**Input:** numAdults = 9, numChildren = 15

**Output:** 5

**Explanation:**

- At `time = 0`, 4 adults and 8 children receive candies from the first bag.
- After the distribution, 5 adults remain in the adults' queue, and 7 children remain ahead of Bob, making him the 8th child in the children's queue.
- At `time = 5`, the second bag is opened, and Bob receives a candy. Therefore, the answer is 5.

**Example 2:**

**Input:** numAdults = 6, numChildren = 16

**Output:** 5

**Explanation:**

- At `time = 0`, 4 adults and 8 children receive candies from the first bag.
- After the distribution, 2 adults remain in the adults' queue, and 8 children remain ahead of Bob, making him the 9th child in the children's queue.
- At `time = 5`, the second bag is opened. The remaining 2 adults receive candies, leaving 10 candies for the children's queue. Since Bob is the 9th child in the queue, he receives a candy. Therefore, the answer is 5.

**Example 3:**

**Input:** numAdults = 7, numChildren = 3

**Output:** 0

**Explanation:**

- At `time = 0`, the first bag is opened. There are 7 adults and 4 children (including Bob), for a total of 11 people.
- The children's queue uses 4 of its 8 candies. Its 4 unused candies go to the adults' queue, giving it 8 candies, enough for all 7 adults.
- Everyone receives a candy, including Bob. Therefore, the answer is 0.

**Constraints:**

- `0 <= numAdults, numChildren <= 100`​​​​​​​

## Hints

- Simulate the candy distribution one bag at a time. Include Bob in the children's count.
- Give each queue its allocated candies, then transfer any unused candies to the other queue.
- Bob receives his candy when the children's queue becomes empty. The first bag is distributed at time 0.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def candyDistribution(self, numAdults: int, numChildren: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int candyDistribution(int numAdults, int numChildren) {
        
    }
};
```
