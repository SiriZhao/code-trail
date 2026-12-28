# Array insertion by hand, with a score for each step

[CodeTrail home](https://github.com/SiriZhao/code-trail/blob/showcase/README.md) · [Beginner guides](https://github.com/SiriZhao/code-trail/blob/showcase/guides/en/index.md) · [Lab book PDF](https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/tutorial/first-lab-en.pdf) · [中文](https://github.com/SiriZhao/code-trail/blob/showcase/guides/zh/dsa.md)

<a href="https://sirizhao.github.io/code-trail/?lang=en#/exams/dsa?task=pen-dsa-insert"><img src="https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/covers/dsa-en.png" width="100%" alt="CodeTrail · Why only 7 out of 10? Trace an insertion and find the lost points."></a>

**[Trace the insertion](https://sirizhao.github.io/code-trail/?lang=en#/exams/dsa?task=pen-dsa-insert)** · [Read and check yourself](https://sirizhao.github.io/code-trail/guides/en/dsa/) · [Download this image](https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/covers/dsa-en.png)

Picture an array as a row of boxes. An **index** is the number on a box, starting at zero. Insert 7 at index 2. That means making room where 8 sits now.

~~~text
0 1 2 3  4 5 6 7
3 5 8 9 12 . . .
~~~

Cover the answer below. If you copy 8 straight into box 3, what happens to the 9 that was there?

## Trace three steps on paper

1. Start on the right. Box 5 is free. Move 12 there from box 4.
2. Move 9 from box 3 to 4, then 8 from box 2 to 3. Box 2 is now available for 7.
3. Read out the occupied boxes. Count only the **old values that moved**. The new 7 doesn’t count. The 3 and 5 stayed put.

[Open the insertion exercise](https://sirizhao.github.io/code-trail/?lang=en#/exams/dsa?task=pen-dsa-insert). Enter the first value moved, the number of moves and the final row with spaces between the values.

<details>
<summary><strong>Check the three answers and their points</strong></summary>

- `12` moved first, worth 3 points.
- `3` old values moved, worth 3 points.
- `3 5 7 8 9 12` is the final order, worth 4 points.

Put 5 in the second field with everything else correct and you get 7 points. Correct just that field for all 10.

<a href="https://sirizhao.github.io/code-trail/?lang=en#/exams/dsa?task=pen-dsa-insert"><picture><source media="(max-width: 640px) and (prefers-reduced-motion: reduce)" srcset="https://raw.githubusercontent.com/SiriZhao/code-trail/5801e40c31352136bc70ffd2e2fa5865a9e8caa3/media/steps-compact-en.png"><source media="(prefers-reduced-motion: reduce)" srcset="https://raw.githubusercontent.com/SiriZhao/code-trail/5801e40c31352136bc70ffd2e2fa5865a9e8caa3/media/steps-en.png"><source media="(max-width: 640px)" srcset="https://raw.githubusercontent.com/SiriZhao/code-trail/5801e40c31352136bc70ffd2e2fa5865a9e8caa3/media/steps-compact-en.gif"><img src="https://raw.githubusercontent.com/SiriZhao/code-trail/5801e40c31352136bc70ffd2e2fa5865a9e8caa3/media/steps-en.gif" width="100%" alt="Real attempt. Changing five shifts to three brings the score from 7 to 10. Open the same question."></picture></a>

</details>

## Try the two ends

Start with the original five values. How many have to move if you append 14 at index 5? What if you insert 1 at index 0? Appending uses a free box, so zero values move. Inserting at the front moves all five.

[Revisit the array lesson](https://sirizhao.github.io/code-trail/?lang=en#/courses/dsa-1) · [Try three tree traversals](https://sirizhao.github.io/code-trail/?lang=en#/exams/dsa?task=pen-dsa-traversal)

---

[Next · Rehearse exam day](https://github.com/SiriZhao/code-trail/blob/showcase/guides/en/exam.md) · [Quiz cards](https://github.com/SiriZhao/code-trail/blob/showcase/cards-en.md) · [Subject list](https://github.com/SiriZhao/code-trail/blob/showcase/subjects-en.md)
