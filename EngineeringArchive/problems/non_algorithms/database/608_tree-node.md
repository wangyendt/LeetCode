---
id: "608"
slug: "tree-node"
difficulty: "Medium"
category: "Database"
tags: ["database"]
ac_rate: 64.90789334648304
likes: 260
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/tree-node/"
leetcode_com_url: "https://leetcode.com/problems/tree-node/"
---

# 608. 树节点 / Tree Node

## 中文题目

表：`Tree`

```
+-------------+------+
| Column Name | Type |
+-------------+------+
| id          | int  |
| p_id        | int  |
+-------------+------+
id 是该表中具有唯一值的列。
该表的每行包含树中节点的 id 及其父节点的 id 信息。
给定的结构总是一个有效的树。
```

树中的每个节点可以是以下三种类型之一：

- **"Leaf"**：节点是叶子节点。
- **"Root"**：节点是树的根节点。
- **"Inner"**：节点既不是叶子节点也不是根节点。

编写一个解决方案来报告树中每个节点的类型。

以 **任意顺序** 返回结果表。

结果格式如下所示。

**示例 1：**

![](https://assets.leetcode.com/uploads/2021/10/22/tree1.jpg)

```
输入：
Tree table:
+----+------+
| id | p_id |
+----+------+
| 1  | null |
| 2  | 1    |
| 3  | 1    |
| 4  | 2    |
| 5  | 2    |
+----+------+
输出：
+----+-------+
| id | type  |
+----+-------+
| 1  | Root  |
| 2  | Inner |
| 3  | Leaf  |
| 4  | Leaf  |
| 5  | Leaf  |
+----+-------+
解释：
节点 1 是根节点，因为它的父节点为空，并且它有子节点 2 和 3。
节点 2 是一个内部节点，因为它有父节点 1 和子节点 4 和 5。
节点 3、4 和 5 是叶子节点，因为它们有父节点而没有子节点。
```

**示例 2：**

![](https://assets.leetcode.com/uploads/2021/10/22/tree2.jpg)

```
输入：
Tree table:
+----+------+
| id | p_id |
+----+------+
| 1  | null |
+----+------+
输出：
+----+-------+
| id | type  |
+----+-------+
| 1  | Root  |
+----+-------+
解释：如果树中只有一个节点，则只需要输出其根属性。
```

**注意：**本题与 [3054. 二叉树节点](https://leetcode.cn/problems/binary-tree-nodes/) 一致。

## English Statement

Table: `Tree`

```
+-------------+------+
| Column Name | Type |
+-------------+------+
| id          | int  |
| p_id        | int  |
+-------------+------+
id is the column with unique values for this table.
Each row of this table contains information about the id of a node and the id of its parent node in a tree.
The given structure is always a valid tree.
```

Each node in the tree can be one of three types:

- **"Leaf"**: if the node is a leaf node.
- **"Root"**: if the node is the root of the tree.
- **"Inner"**: If the node is neither a leaf node nor a root node.

Write a solution to report the type of each node in the tree.

Return the result table in **any order**.

The result format is in the following example.

**Example 1:**

![](https://assets.leetcode.com/uploads/2021/10/22/tree1.jpg)

```
Input: 
Tree table:
+----+------+
| id | p_id |
+----+------+
| 1  | null |
| 2  | 1    |
| 3  | 1    |
| 4  | 2    |
| 5  | 2    |
+----+------+
Output: 
+----+-------+
| id | type  |
+----+-------+
| 1  | Root  |
| 2  | Inner |
| 3  | Leaf  |
| 4  | Leaf  |
| 5  | Leaf  |
+----+-------+
Explanation: 
Node 1 is the root node because its parent node is null and it has child nodes 2 and 3.
Node 2 is an inner node because it has parent node 1 and child node 4 and 5.
Nodes 3, 4, and 5 are leaf nodes because they have parent nodes and they do not have child nodes.
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2021/10/22/tree2.jpg)

```
Input: 
Tree table:
+----+------+
| id | p_id |
+----+------+
| 1  | null |
+----+------+
Output: 
+----+-------+
| id | type  |
+----+-------+
| 1  | Root  |
+----+-------+
Explanation: If there is only one node on the tree, you only need to output its root attributes.
```

**Note:** This question is the same as [3054: Binary Tree Nodes.](https://leetcode.com/problems/binary-tree-nodes/description/)

## Hints

- You can judge the node type by querying whether the node's id shows up in p\_id column and whether the node's p\_id is null.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

_No starter code available._

## C++ Starter Code

_No starter code available._
