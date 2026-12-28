# SQL 入门刷题，在浏览器查询名单并排序

[中文首页](https://github.com/SiriZhao/code-trail) · [新手指南](https://github.com/SiriZhao/code-trail/blob/showcase/guides/zh/index.md) · [实验手册 PDF](https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/tutorial/first-lab-zh.pdf) · [English](https://github.com/SiriZhao/code-trail/blob/showcase/guides/en/sql.md)

<a href="https://sirizhao.github.io/code-trail/?lang=zh#/practice/sql-roster"><img src="https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/covers/sql-zh.png" width="100%" alt="CodeTrail 码途 · 名单为什么乱了序？ 写下第一条按学号排序的查询"></a>

**[打开 SQL 练习](https://sirizhao.github.io/code-trail/?lang=zh#/practice/sql-roster)** · [图解与随堂小测](https://sirizhao.github.io/code-trail/guides/sql/) · [下载本页分享图](https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/covers/sql-zh.png)

SQL 用来向一张或几张表提问。把一张表想成点名册，每行是一位同学，每列是一类信息。这一次需要学号和姓名，按学号从小到大排列。

## 写一条有三个部分的查询

打开[名单练习](https://sirizhao.github.io/code-trail/?lang=zh#/practice/sql-roster)。题目给了名叫 `member` 的表。把编辑框里的 `SELECT 0;` 替换成下面三行，保留题目提供的数据。

~~~sql
SELECT id, name
FROM member
ORDER BY id;
~~~

- `SELECT` 说明要看哪些列，先学号，后姓名。
- `FROM` 说明数据从哪张表来。
- `ORDER BY` 说明按哪列排序。这里默认小的编号在前。

点 **运行样例**，对照第一个例子的前两行。竖线隔开两列，看到 `1|Lin` 和 `2|Ali` 就找对了。再点 **提交本地测试**，这条查询能通过 8 组。

<a href="https://sirizhao.github.io/code-trail/?lang=zh#/practice/sql-roster"><img src="https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/tutorial/sql-roster-zh.png" width="100%" alt="在浏览器里查询成员名单，按学号排序后通过 8 组本地测试"></a>

## 同名的人要不要删掉？

题目说学号唯一，名字可以重复。想象学号 3 和 5 的同学都叫 Lin，他们都要出现在结果中。若只按名字显示、还删掉重复名字，就少了一位同学。

## 再试一道会漏人的题

打开 [SQL 左连接自测](https://sirizhao.github.io/code-trail/learn/sql/)。三位学生中，第一位有两次已批改提交，第二位的提交还没批改，第三位没有提交。先猜第二行的计数。把过滤条件写在连接里，第二位学生仍有一行，能数到的已批改记录却是 0。

[开始校园数据库练习](https://sirizhao.github.io/code-trail/?lang=zh#/plans/sql-campus?language=sql) · [找教室预约冲突](https://sirizhao.github.io/code-trail/?lang=zh#/practice/sql-rooms-clashes)

---

[下一页 · 第一张网页写什么？](https://github.com/SiriZhao/code-trail/blob/showcase/guides/zh/web.md) · [自测卡](https://github.com/SiriZhao/code-trail/blob/showcase/cards-zh.md) · [全科目录](https://github.com/SiriZhao/code-trail/blob/showcase/subjects-zh.md)
