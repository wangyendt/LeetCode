---
id: "1847"
slug: "closest-room"
difficulty: "Hard"
category: "Algorithms"
tags: ["array","binary-search","ordered-set","sorting"]
ac_rate: 51.05304357550229
likes: 88
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/closest-room/"
leetcode_com_url: "https://leetcode.com/problems/closest-room/"
---

# 1847. 最近的房间 / Closest Room

## 中文题目

一个酒店里有 `n` 个房间，这些房间用二维整数数组 `rooms` 表示，其中 `rooms[i] = [roomIdi, sizei]` 表示有一个房间号为 `roomIdi` 的房间且它的面积为 `sizei` 。每一个房间号 `roomIdi` 保证是 **独一无二** 的。

同时给你 `k` 个查询，用二维数组 `queries` 表示，其中 `queries[j] = [preferredj, minSizej]` 。第 `j` 个查询的答案是满足如下条件的房间 `id` ：

- 房间的面积 **至少** 为 `minSizej` ，且
- `abs(id - preferredj)` 的值 **最小** ，其中 `abs(x)` 是 `x` 的绝对值。

如果差的绝对值有 **相等** 的，选择 **最小** 的 `id` 。如果 **没有满足条件的房间** ，答案为 `-1` 。

请你返回长度为 `k` 的数组 `answer` ，其中 `answer[j]` 为第 `j` 个查询的结果。

**示例 1：**

```
输入：rooms = [[2,2],[1,2],[3,2]], queries = [[3,1],[3,3],[5,2]]
输出：[3,-1,3]
解释：查询的答案如下：
查询 [3,1] ：房间 3 的面积为 2 ，大于等于 1 ，且号码是最接近 3 的，为 abs(3 - 3) = 0 ，所以答案为 3 。
查询 [3,3] ：没有房间的面积至少为 3 ，所以答案为 -1 。
查询 [5,2] ：房间 3 的面积为 2 ，大于等于 2 ，且号码是最接近 5 的，为 abs(3 - 5) = 2 ，所以答案为 3 。
```

**示例 2：**

```
输入：rooms = [[1,4],[2,3],[3,5],[4,1],[5,2]], queries = [[2,3],[2,4],[2,5]]
输出：[2,1,3]
解释：查询的答案如下：
查询 [2,3] ：房间 2 的面积为 3 ，大于等于 3 ，且号码是最接近的，为 abs(2 - 2) = 0 ，所以答案为 2 。
查询 [2,4] ：房间 1 和 3 的面积都至少为 4 ，答案为 1 因为它房间编号更小。
查询 [2,5] ：房间 3 是唯一面积大于等于 5 的，所以答案为 3 。
```

**提示：**

- `n == rooms.length`
- `1 <= n <= 105`
- `k == queries.length`
- `1 <= k <= 104`
- `1 <= roomIdi, preferredj <= 107`
- `1 <= sizei, minSizej <= 107`

## English Statement

There is a hotel with `n` rooms. The rooms are represented by a 2D integer array `rooms` where `rooms[i] = [roomIdi, sizei]` denotes that there is a room with room number `roomIdi` and size equal to `sizei`. Each `roomIdi` is guaranteed to be **unique**.

You are also given `k` queries in a 2D array `queries` where `queries[j] = [preferredj, minSizej]`. The answer to the `jth` query is the room number `id` of a room such that:

- The room has a size of **at least** `minSizej`, and
- `abs(id - preferredj)` is **minimized**, where `abs(x)` is the absolute value of `x`.

If there is a **tie** in the absolute difference, then use the room with the **smallest** such `id`. If there is **no such room**, the answer is `-1`.

Return *an array* `answer` *of length* `k` *where* `answer[j]` *contains the answer to the* `jth` *query*.

**Example 1:**

```
Input: rooms = [[2,2],[1,2],[3,2]], queries = [[3,1],[3,3],[5,2]]
Output: [3,-1,3]
Explanation: The answers to the queries are as follows:
Query = [3,1]: Room number 3 is the closest as abs(3 - 3) = 0, and its size of 2 is at least 1. The answer is 3.
Query = [3,3]: There are no rooms with a size of at least 3, so the answer is -1.
Query = [5,2]: Room number 3 is the closest as abs(3 - 5) = 2, and its size of 2 is at least 2. The answer is 3.
```

**Example 2:**

```
Input: rooms = [[1,4],[2,3],[3,5],[4,1],[5,2]], queries = [[2,3],[2,4],[2,5]]
Output: [2,1,3]
Explanation: The answers to the queries are as follows:
Query = [2,3]: Room number 2 is the closest as abs(2 - 2) = 0, and its size of 3 is at least 3. The answer is 2.
Query = [2,4]: Room numbers 1 and 3 both have sizes of at least 4. The answer is 1 since it is smaller.
Query = [2,5]: Room number 3 is the only room with a size of at least 5. The answer is 3.
```

**Constraints:**

- `n == rooms.length`
- `1 <= n <= 105`
- `k == queries.length`
- `1 <= k <= 104`
- `1 <= roomIdi, preferredj <= 107`
- `1 <= sizei, minSizej <= 107`

## Hints

- Is there a way to sort the queries so it's easier to search the closest room larger than the size?
- Use binary search to speed up the search time.

## Similar Questions

- [每一个查询的最大美丽值](https://leetcode.cn/problems/most-beautiful-item-for-each-query/) (Medium)
- [杀死所有怪物的最短时间](https://leetcode.cn/problems/minimum-time-to-kill-all-monsters/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def closestRoom(self, rooms: List[List[int]], queries: List[List[int]]) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> closestRoom(vector<vector<int>>& rooms, vector<vector<int>>& queries) {
        
    }
};
```
