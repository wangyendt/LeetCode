---
id: "2424"
slug: "longest-uploaded-prefix"
difficulty: "Medium"
category: "Algorithms"
tags: ["union-find","design","binary-indexed-tree","segment-tree","hash-table","binary-search","ordered-set","heap-priority-queue"]
ac_rate: 58.52141107948905
likes: 26
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/longest-uploaded-prefix/"
leetcode_com_url: "https://leetcode.com/problems/longest-uploaded-prefix/"
---

# 2424. 最长上传前缀 / Longest Uploaded Prefix

## 中文题目

给你一个 `n` 个视频的上传序列，每个视频编号为 `1` 到 `n` 之间的 **不同** 数字，你需要依次将这些视频上传到服务器。请你实现一个数据结构，在上传的过程中计算 **最长上传前缀** 。

如果 **闭区间** `1` 到 `i` 之间的视频全部都已经被上传到服务器，那么我们称 `i` 是上传前缀。最长上传前缀指的是符合定义的 `i` 中的 **最大值** 。  
   
 请你实现 `LUPrefix` 类：

- `LUPrefix(int n)` 初始化一个 `n` 个视频的流对象。
- `void upload(int video)` 上传 `video` 到服务器。
- `int longest()` 返回上述定义的 **最长上传前缀** 的长度。

**示例 1：**

```
输入：
["LUPrefix", "upload", "longest", "upload", "longest", "upload", "longest"]
[[4], [3], [], [1], [], [2], []]
输出：
[null, null, 0, null, 1, null, 3]

解释：
LUPrefix server = new LUPrefix(4);   // 初始化 4个视频的上传流
server.upload(3);                    // 上传视频 3 。
server.longest();                    // 由于视频 1 还没有被上传，最长上传前缀是 0 。
server.upload(1);                    // 上传视频 1 。
server.longest();                    // 前缀 [1] 是最长上传前缀，所以我们返回 1 。
server.upload(2);                    // 上传视频 2 。
server.longest();                    // 前缀 [1,2,3] 是最长上传前缀，所以我们返回 3 。
```

**提示：**

- `1 <= n <= 105`
- `1 <= video <= 105`
- `video` 中所有值 **互不相同** 。
- `upload` 和 `longest` **总调用** 次数至多不超过 `2 * 105` 次。
- 至少会调用 `longest` 一次。

## English Statement

You are given a stream of `n` videos, each represented by a **distinct** number from `1` to `n` that you need to "upload" to a server. You need to implement a data structure that calculates the length of the **longest uploaded prefix** at various points in the upload process.

We consider `i` to be an uploaded prefix if all videos in the range `1` to `i` (**inclusive**) have been uploaded to the server. The longest uploaded prefix is the **maximum** value of `i` that satisfies this definition.  
   
 Implement the ` LUPrefix  `class:

- `LUPrefix(int n)` Initializes the object for a stream of `n` videos.
- `void upload(int video)` Uploads `video` to the server.
- `int longest()` Returns the length of the **longest uploaded prefix** defined above.

**Example 1:**

```
Input
["LUPrefix", "upload", "longest", "upload", "longest", "upload", "longest"]
[[4], [3], [], [1], [], [2], []]
Output
[null, null, 0, null, 1, null, 3]

Explanation
LUPrefix server = new LUPrefix(4);   // Initialize a stream of 4 videos.
server.upload(3);                    // Upload video 3.
server.longest();                    // Since video 1 has not been uploaded yet, there is no prefix.
                                     // So, we return 0.
server.upload(1);                    // Upload video 1.
server.longest();                    // The prefix [1] is the longest uploaded prefix, so we return 1.
server.upload(2);                    // Upload video 2.
server.longest();                    // The prefix [1,2,3] is the longest uploaded prefix, so we return 3.
```

**Constraints:**

- `1 <= n <= 105`
- `1 <= video <= n`
- All values of `video` are **distinct**.
- At most `2 * 105` calls **in total** will be made to `upload` and `longest`.
- At least one call will be made to `longest`.

## Hints

- Maintain an array keeping track of whether video “i” has been uploaded yet.

## Similar Questions

- [设计有序流](https://leetcode.cn/problems/design-an-ordered-stream/) (Easy)
- [求出数组的 X 值 II](https://leetcode.cn/problems/find-x-value-of-array-ii/) (Hard)

## Python3 Starter Code

```python
class LUPrefix:

    def __init__(self, n: int):
        

    def upload(self, video: int) -> None:
        

    def longest(self) -> int:
        


# Your LUPrefix object will be instantiated and called as such:
# obj = LUPrefix(n)
# obj.upload(video)
# param_2 = obj.longest()
```

## C++ Starter Code

```cpp
class LUPrefix {
public:
    LUPrefix(int n) {
        
    }
    
    void upload(int video) {
        
    }
    
    int longest() {
        
    }
};

/**
 * Your LUPrefix object will be instantiated and called as such:
 * LUPrefix* obj = new LUPrefix(n);
 * obj->upload(video);
 * int param_2 = obj->longest();
 */
```
