# Java ArrayList practice, removing a position or a value

[CodeTrail home](https://github.com/SiriZhao/code-trail/blob/showcase/README.md) · [Beginner guides](https://github.com/SiriZhao/code-trail/blob/showcase/guides/en/index.md) · [Lab book PDF](https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/tutorial/first-lab-en.pdf) · [中文](https://github.com/SiriZhao/code-trail/blob/showcase/guides/zh/java.md)

<a href="https://sirizhao.github.io/code-trail/learn/en/java/"><img src="https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/covers/java-en.png" width="100%" alt="CodeTrail · Does 1 or 7 go? Trace two removals on paper."></a>

**[Try the Java quiz](https://sirizhao.github.io/code-trail/learn/en/java/)** · [Read and check yourself](https://sirizhao.github.io/code-trail/guides/en/java/) · [Download this image](https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/covers/java-en.png)

Write `1 7 9 1` on paper. Number the four positions from zero. Today you’re tracing just two removals. **You can solve the card without sending any code.**

## Predict the first line

[Open the Java collection quiz](https://sirizhao.github.io/code-trail/learn/en/java/). Two values in the list are 1, yet this call removes 7. Put a finger on index 1 and see what sits there.

~~~java
a.remove(1)
~~~

Here 1 means a **position**. The first box is 0 and the second is 1. The method returns the value it removed, 7. The list now holds `1 9 1`.

## Now remove a value

The next call passes `Integer.valueOf(1)`. This makes 1 an integer object to look for. The method removes the first element whose **value is 1**. It found a match, so it returns `true`. The list is now `9 1` and `a.get(0)` gives 9.

| Printed result | Remaining list |
| --- | --- |
| `7` | `1 9 1` |
| `true` | `9 1` |
| `9` | `9 1` |

[Trace all three steps](https://sirizhao.github.io/code-trail/?lang=en#/exams/java?task=pen-java-remove). Explain it to a partner. The first call specified a seat number. The second looked for a particular value in one of the seats.

**Change the list.** Start with `4 1 4`. Removing index 1 gets rid of the only 1. Looking for the value 1 afterwards will return `false`.

You can read, predict and trace without an online run. If you choose to execute Java code, review the external destination and what it will receive. Services may be unavailable or retain submissions. You can stay with the tracing activity.

---

[Next · Does zero count?](https://github.com/SiriZhao/code-trail/blob/showcase/guides/en/javascript.md) · [Quiz cards](https://github.com/SiriZhao/code-trail/blob/showcase/cards-en.md) · [Subject list](https://github.com/SiriZhao/code-trail/blob/showcase/subjects-en.md)
