---
id: "1733"
slug: "minimum-number-of-people-to-teach"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","array","hash-table"]
ac_rate: 60.99095840867993
likes: 63
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/minimum-number-of-people-to-teach/"
leetcode_com_url: "https://leetcode.com/problems/minimum-number-of-people-to-teach/"
---

# 1733. 需要教语言的最少人数 / Minimum Number of People to Teach

## 中文题目

在一个由 `m` 个用户组成的社交网络里，我们获取到一些用户之间的好友关系。两个用户之间可以相互沟通的条件是他们都掌握同一门语言。

给你一个整数 `n` ，数组 `languages` 和数组 `friendships` ，它们的含义如下：

- 总共有 `n` 种语言，编号从 `1` 到 `n` 。
- `languages[i]` 是第 `i` 位用户掌握的语言集合。
- `friendships[i] = [u​​​​​​i​​​, v​​​​​​i]` 表示 `u​​​​​​​​​​​i`​​​​​ 和 `vi` 为好友关系。

你可以选择 **一门** 语言并教会一些用户，使得所有好友之间都可以相互沟通。请返回你 **最少** 需要教会多少名用户。

请注意，好友关系没有传递性，也就是说如果 `x` 和 `y` 是好友，且 `y` 和 `z` 是好友， `x` 和 `z` 不一定是好友。

**示例 1：**

```
输入：n = 2, languages = [[1],[2],[1,2]], friendships = [[1,2],[1,3],[2,3]]
输出：1
解释：你可以选择教用户 1 第二门语言，也可以选择教用户 2 第一门语言。
```

**示例 2：**

```
输入：n = 3, languages = [[2],[1,3],[1,2],[3]], friendships = [[1,4],[1,2],[3,4],[2,3]]
输出：2
解释：教用户 1 和用户 3 第三门语言，需要教 2 名用户。
```

**提示：**

- `2 <= n <= 500`
- `languages.length == m`
- `1 <= m <= 500`
- `1 <= languages[i].length <= n`
- `1 <= languages[i][j] <= n`
- `1 <= u​​​​​​i < v​​​​​​i <= languages.length`
- `1 <= friendships.length <= 500`
- 所有的好友关系 `(u​​​​​i, v​​​​​​i)` 都是唯一的。
- `languages[i]` 中包含的值互不相同。

## English Statement

On a social network consisting of `m` users and some friendships between users, two users can communicate with each other if they know a common language.

You are given an integer `n`, an array `languages`, and an array `friendships` where:

- There are `n` languages numbered `1` through `n`,
- `languages[i]` is the set of languages the `i​​​​​​th`​​​​ user knows, and
- `friendships[i] = [u​​​​​​i​​​, v​​​​​​i]` denotes a friendship between the users `u​​​​​​​​​​​i`​​​​​ and `vi`.

You can choose **one** language and teach it to some users so that all friends can communicate with each other. Return *the* ***minimum*** *number of users you need to teach.*

Note that friendships are not transitive, meaning if `x` is a friend of `y` and `y` is a friend of `z`, this doesn't guarantee that `x` is a friend of `z`.

**Example 1:**

```
Input: n = 2, languages = [[1],[2],[1,2]], friendships = [[1,2],[1,3],[2,3]]
Output: 1
Explanation: You can either teach user 1 the second language or user 2 the first language.
```

**Example 2:**

```
Input: n = 3, languages = [[2],[1,3],[1,2],[3]], friendships = [[1,4],[1,2],[3,4],[2,3]]
Output: 2
Explanation: Teach the third language to users 1 and 3, yielding two users to teach.
```

**Constraints:**

- `2 <= n <= 500`
- `languages.length == m`
- `1 <= m <= 500`
- `1 <= languages[i].length <= n`
- `1 <= languages[i][j] <= n`
- `1 <= u​​​​​​i < v​​​​​​i <= languages.length`
- `1 <= friendships.length <= 500`
- All tuples `(u​​​​​i, v​​​​​​i)` are unique
- `languages[i]` contains only unique values

## Hints

- You can just use brute force and find out for each language the number of users you need to teach
- Note that a user can appear in multiple friendships but you need to teach that user only once

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minimumTeachings(self, n: int, languages: List[List[int]], friendships: List[List[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minimumTeachings(int n, vector<vector<int>>& languages, vector<vector<int>>& friendships) {
        
    }
};
```
