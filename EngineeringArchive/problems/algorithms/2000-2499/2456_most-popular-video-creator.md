---
id: "2456"
slug: "most-popular-video-creator"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","hash-table","string","sorting","heap-priority-queue"]
ac_rate: 39.659890539483975
likes: 24
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/most-popular-video-creator/"
leetcode_com_url: "https://leetcode.com/problems/most-popular-video-creator/"
---

# 2456. 最流行的视频创作者 / Most Popular Video Creator

## 中文题目

给你两个字符串数组 `creators` 和 `ids` ，和一个整数数组 `views` ，所有数组的长度都是 `n` 。平台上第 `i` 个视频者是 `creator[i]` ，视频分配的 id 是 `ids[i]` ，且播放量为 `views[i]` 。

视频创作者的 **流行度** 是该创作者的 **所有** 视频的播放量的 **总和** 。请找出流行度 **最高** 创作者以及该创作者播放量 **最大** 的视频的 id 。

- 如果存在多个创作者流行度都最高，则需要找出所有符合条件的创作者。
- 如果某个创作者存在多个播放量最高的视频，则只需要找出字典序最小的 `id` 。

返回一个二维字符串数组 `answer` ，其中 `answer[i] = [creatori, idi]` 表示 `creatori` 的流行度 **最高** 且其最流行的视频 id 是 `idi` ，可以按任何顺序返回该结果*。*

**示例 1：**

```
输入：creators = ["alice","bob","alice","chris"], ids = ["one","two","three","four"], views = [5,10,5,4]
输出：[["alice","one"],["bob","two"]]
解释：
alice 的流行度是 5 + 5 = 10 。
bob 的流行度是 10 。
chris 的流行度是 4 。
alice 和 bob 是流行度最高的创作者。
bob 播放量最高的视频 id 为 "two" 。
alice 播放量最高的视频 id 是 "one" 和 "three" 。由于 "one" 的字典序比 "three" 更小，所以结果中返回的 id 是 "one" 。
```

**示例 2：**

```
输入：creators = ["alice","alice","alice"], ids = ["a","b","c"], views = [1,2,2]
输出：[["alice","b"]]
解释：
id 为 "b" 和 "c" 的视频都满足播放量最高的条件。
由于 "b" 的字典序比 "c" 更小，所以结果中返回的 id 是 "b" 。
```

**提示：**

- `n == creators.length == ids.length == views.length`
- `1 <= n <= 105`
- `1 <= creators[i].length, ids[i].length <= 5`
- `creators[i]` 和 `ids[i]` 仅由小写英文字母组成
- `0 <= views[i] <= 105`

## English Statement

You are given two string arrays `creators` and `ids`, and an integer array `views`, all of length `n`. The `ith` video on a platform was created by `creators[i]`, has an id of `ids[i]`, and has `views[i]` views.

The **popularity** of a creator is the **sum** of the number of views on **all** of the creator's videos. Find the creator with the **highest** popularity and the id of their **most** viewed video.

- If multiple creators have the highest popularity, find all of them.
- If multiple videos have the highest view count for a creator, find the lexicographically **smallest** id.

Note: It is possible for different videos to have the same `id`, meaning that `id`s do not uniquely identify a video. For example, two videos with the same ID are considered as distinct videos with their own viewcount.

Return a **2D array** of **strings** `answer` where `answer[i] = [creatorsi, idi]` means that `creatorsi` has the **highest** popularity and `idi` is the **id** of their most **popular** video. The answer can be returned in any order.

**Example 1:**

**Input:** creators = \["alice","bob","alice","chris"\], ids = \["one","two","three","four"\], views = \[5,10,5,4\]

**Output:** \[\["alice","one"\],\["bob","two"\]\]

**Explanation:**

The popularity of alice is 5 + 5 = 10.  
 The popularity of bob is 10.  
 The popularity of chris is 4.  
 alice and bob are the most popular creators.  
 For bob, the video with the highest view count is "two".  
 For alice, the videos with the highest view count are "one" and "three". Since "one" is lexicographically smaller than "three", it is included in the answer.

**Example 2:**

**Input:** creators = \["alice","alice","alice"\], ids = \["a","b","c"\], views = \[1,2,2\]

**Output:** \[\["alice","b"\]\]

**Explanation:**

The videos with id "b" and "c" have the highest view count.  
 Since "b" is lexicographically smaller than "c", it is included in the answer.

**Constraints:**

- `n == creators.length == ids.length == views.length`
- `1 <= n <= 105`
- `1 <= creators[i].length, ids[i].length <= 5`
- `creators[i]` and `ids[i]` consist only of lowercase English letters.
- `0 <= views[i] <= 105`

## Hints

- Use a hash table to store and categorize videos based on their creator.
- For each creator, iterate through all their videos and use three variables to keep track of their popularity, their most popular video, and the id of their most popular video.

## Similar Questions

- [设计视频共享平台](https://leetcode.cn/problems/design-video-sharing-platform/) (Hard)
- [设计食物评分系统](https://leetcode.cn/problems/design-a-food-rating-system/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def mostPopularCreator(self, creators: List[str], ids: List[str], views: List[int]) -> List[List[str]]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<vector<string>> mostPopularCreator(vector<string>& creators, vector<string>& ids, vector<int>& views) {
        
    }
};
```
