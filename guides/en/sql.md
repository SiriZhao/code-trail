# Beginner SQL exercises with SELECT, FROM and ORDER BY

[CodeTrail home](https://github.com/SiriZhao/code-trail/blob/showcase/README.md) · [Beginner guides](https://github.com/SiriZhao/code-trail/blob/showcase/guides/en/index.md) · [Lab book PDF](https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/tutorial/first-lab-en.pdf) · [中文](https://github.com/SiriZhao/code-trail/blob/showcase/guides/zh/sql.md)

<a href="https://sirizhao.github.io/code-trail/?lang=en#/practice/sql-roster"><img src="https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/covers/sql-en.png" width="100%" alt="CodeTrail · Who comes first? Order a query by student ID."></a>

**[Query the roster](https://sirizhao.github.io/code-trail/?lang=en#/practice/sql-roster)** · [Read and check yourself](https://sirizhao.github.io/code-trail/guides/en/sql/) · [Download this image](https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/covers/sql-en.png)

SQL asks questions about tables. Imagine a class list with one student per row and one kind of information per column. This time you need IDs and names, in increasing ID order.

## A query with three parts

Open [Roll call](https://sirizhao.github.io/code-trail/?lang=en#/practice/sql-roster). The table is named `member`. Replace `SELECT 0;` in the editor with the three lines below. Leave the supplied data in place.

~~~sql
SELECT id, name
FROM member
ORDER BY id;
~~~

- `SELECT` chooses the columns. Put the ID first and the name second.
- `FROM` names the table to read.
- `ORDER BY` sets the order. Smaller IDs come first by default here.

Choose **Run examples**. Check the first two rows of the first example. A vertical bar separates the columns. Look for `1|Lin` and `2|Ali`. Now choose **Submit tests**. This query passes eight cases.

<a href="https://sirizhao.github.io/code-trail/?lang=en#/practice/sql-roster"><img src="https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/tutorial/sql-roster-en.png" width="100%" alt="Selecting the roster in ID order passes all eight local SQL tests"></a>

## Should you remove duplicate names?

IDs are unique, but names can repeat. Imagine that students 3 and 5 are both named Lin. Both belong in the output. Picking just the name and removing duplicates would lose a student.

## Try a query that can lose people

Open the [SQL left join quiz](https://sirizhao.github.io/code-trail/learn/en/sql/). The first student has two graded submissions. The second has work waiting for a grade. The third hasn’t submitted anything. Predict the second count. Keeping the condition in the join preserves the second student’s row, with zero graded submissions to count.

[Follow the campus database plan](https://sirizhao.github.io/code-trail/?lang=en#/plans/sql-campus?language=sql) · [Find room booking conflicts](https://sirizhao.github.io/code-trail/?lang=en#/practice/sql-rooms-clashes)

---

[Next · Build a tiny web page](https://github.com/SiriZhao/code-trail/blob/showcase/guides/en/web.md) · [Quiz cards](https://github.com/SiriZhao/code-trail/blob/showcase/cards-en.md) · [Subject list](https://github.com/SiriZhao/code-trail/blob/showcase/subjects-en.md)
