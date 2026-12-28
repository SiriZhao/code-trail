# Ten minutes to save a zero

[CodeTrail](https://github.com/SiriZhao/code-trail/blob/showcase/README.md) · [Study desk](https://sirizhao.github.io/code-trail/?lang=en) · [Subjects and exams](https://github.com/SiriZhao/code-trail/blob/showcase/subjects-en.md) · [简体中文](https://github.com/SiriZhao/code-trail/blob/showcase/start-zh.md) · [Browse the illustrated guides](https://sirizhao.github.io/code-trail/guides/en/) · [Check your first prediction](https://sirizhao.github.io/code-trail/guides/en/first-program/#try)

**New here?** [Change a greeting](https://github.com/SiriZhao/code-trail/blob/showcase/guides/en/first-program.md) · [Choose a subject](https://github.com/SiriZhao/code-trail/blob/showcase/guides/en/choose.md) · [41 quiz cards](https://github.com/SiriZhao/code-trail/blob/showcase/cards-en.md) · [Get the lab book](https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/tutorial/first-lab-en.pdf)

[Get the 40-page handbook](https://raw.githubusercontent.com/SiriZhao/code-trail/ac3dd7ab8780e82cf78283f901b9cd501abbf7ba/handbooks/codetrail-handbook-en.pdf) · [See sample pages](https://github.com/SiriZhao/code-trail/blob/showcase/handbooks/README.md)  Pick a topic on page 3 and check your answers on pages 38–39.

A student gets 63 on the first exam and zero on the resit. The school records the resit whenever the student takes it. **Why might a program report 63?** Work through the four steps below in a browser. You can start at any step.

## 1 minute · Make a prediction

Open the [Python warm-up](https://sirizhao.github.io/code-trail/learn/en/python/). The first line looks up `a` and `c`, each with a default of `-1`. Write down your prediction, then select A, B or C. You can try again. This part is ungraded.

## 2 minutes · Trace three lines

[Open the full question](https://sirizhao.github.io/code-trail/?lang=en#/exams/python?task=pen-python-truth). Enter two numbers separated by a space in each of the first two boxes, then a single number in the third. Select **Grade and explain**. Which line surprised you?

<details>
<summary>Check the reasoning after you try</summary>

- The first line prints `0 -1`. The dictionary has a key for `a` and none for `c`. Only the missing key gets the default.
- The second line prints `-1 -1`. Both `0` and `None` are falsy, so `or` takes the right-hand value twice.
- The last line prints `1`. Only one value is different from `None`. It happens to be zero.

</details>

## 2 minutes · Fill in one condition

[Choose the missing expression](https://sirizhao.github.io/code-trail/?lang=en#/practice/python-read-3) so the program keeps the zero. Think about how your choice would handle 0, 9 and `None`. Which one should trigger a fallback? Select **Check answer** or revisit [chapter 3](https://sirizhao.github.io/code-trail/?lang=en#/courses/python-3).

## 5 minutes · Test the program

Open [A zero on the resit](https://sirizhao.github.io/code-trail/?lang=en#/practice/lab-python-attempts). The starter reads the two scores into `original` and `resit`, converting each dash to `None`. The only line you need to replace in `solve` is `return ""`.

| Input | Output | Reason |
| --- | --- | --- |
| `63 0` | `0` | A zero on the resit counts. |
| `0 -` | `0` | Keep the original if there was no resit. |
| `- 72` | `72` | Only the resit has a score. |
| `- -` | `ABS` | The student missed both. |

Select **Run examples**, then **Submit tests**. To reproduce a common bug, try `return resit or original or "ABS"`. It passes **5 of 8** tests. Open the first failure. For `63 0` the program skips a valid zero and returns 63.

<details>
<summary>See one solution if you get stuck</summary>

Check the resit first, then the original. Inside the function, line up the two `if` statements with the last `return`. The first recorded mark wins.

~~~python
if resit is not None:
    return resit
if original is None:
    return "ABS"
return original
~~~

Submit again. All **8 of 8** tests should pass. Why would `resit != 0` be a poor test of whether the student took the resit?

</details>

## Four more puzzles to try

**[Python · Copy a roster](https://sirizhao.github.io/code-trail/?lang=en#/practice/lab-python-roster-copy)**. Try `ABC/DE`. The original should still be `ABC/DE` after the copy changes to `AB/CDE`. If both change together, check whether they share the same inner lists.

<details>
<summary>See a solution and eight local tests in dark mode</summary>

<a href="https://sirizhao.github.io/code-trail/?lang=en#/practice/lab-python-roster-copy"><img src="https://raw.githubusercontent.com/SiriZhao/code-trail/5801e40c31352136bc70ffd2e2fa5865a9e8caa3/media/lab-en.png" width="100%" alt="The Python roster lab in dark mode with a sample solution and local test results"></a>

</details>

**[SQL · Can two clubs book the same room?](https://sirizhao.github.io/code-trail/?lang=en#/practice/sql-rooms-clashes)** One meeting ends at 10 and the next starts at 10. Is that a conflict? Sketch both intervals before writing the query.

<details>
<summary>See the tables, query and test results</summary>

<a href="https://sirizhao.github.io/code-trail/?lang=en#/practice/sql-rooms-clashes"><img src="https://raw.githubusercontent.com/SiriZhao/code-trail/5801e40c31352136bc70ffd2e2fa5865a9e8caa3/media/sql-en.png" width="100%" alt="A local SQL query checking overlapping reservations"></a>

</details>

**[CSS · Stripe the data rows](https://sirizhao.github.io/code-trail/?lang=en#/practice/css-lab-campus-stripes)**. Keep the header white. Watch rows two and four in the preview as you work, then select **Check page** to run five checks.

<details>
<summary>See the editor and live preview</summary>

<a href="https://sirizhao.github.io/code-trail/?lang=en#/practice/css-lab-campus-stripes"><img src="https://raw.githubusercontent.com/SiriZhao/code-trail/5801e40c31352136bc70ffd2e2fa5865a9e8caa3/media/work-en.png" width="100%" alt="The CSS editor and striped table preview after all five checks passed"></a>

</details>

**[Algorithms · Can a detour be cheaper?](https://sirizhao.github.io/code-trail/?lang=en#/courses/dsa-17)** The direct route from 0 to 1 costs 9. Step through the distance table. When does going via 2 bring the cost down to 3?

<a href="https://sirizhao.github.io/code-trail/?lang=en#/courses/dsa-17"><img src="https://raw.githubusercontent.com/SiriZhao/code-trail/5801e40c31352136bc70ffd2e2fa5865a9e8caa3/media/path-en.png" width="100%" alt="Chapter 17. Walk through the shortest-path distance table"></a>

## A short classroom activity

1. Print [six quiz cards](https://raw.githubusercontent.com/SiriZhao/code-trail/5801e40c31352136bc70ffd2e2fa5865a9e8caa3/media/cards-en.pdf) and cut along the dotted lines. Give one to each group, or project the PDF and click the answers.
2. Ask students to circle an option before comparing notes with a partner. Have them explain their reasoning even when they agree.
3. Scan the QR code and choose the original answer to get feedback. Try the full question and mark the step that took the most thought.
4. Assign a page from the [workbook](https://sirizhao.github.io/code-trail/worksheets/en.pdf) or pick a different [practice exam](https://github.com/SiriZhao/code-trail/blob/showcase/subjects-en.md) in the same subject. Students keep their own progress records.

<p align="center"><a href="https://raw.githubusercontent.com/SiriZhao/code-trail/5801e40c31352136bc70ffd2e2fa5865a9e8caa3/media/quiz-en.png"><img width="45%" src="https://raw.githubusercontent.com/SiriZhao/code-trail/5801e40c31352136bc70ffd2e2fa5865a9e8caa3/media/quiz-en.png" alt="Python output challenge to share with the class"></a>　<a href="https://raw.githubusercontent.com/SiriZhao/code-trail/5801e40c31352136bc70ffd2e2fa5865a9e8caa3/media/poster-en.png"><img width="45%" src="https://raw.githubusercontent.com/SiriZhao/code-trail/5801e40c31352136bc70ffd2e2fa5865a9e8caa3/media/poster-en.png" alt="Classroom poster with six warm-up questions"></a></p>

[Save the challenge](https://raw.githubusercontent.com/SiriZhao/code-trail/5801e40c31352136bc70ffd2e2fa5865a9e8caa3/media/quiz-en.png) · [Save the poster](https://raw.githubusercontent.com/SiriZhao/code-trail/5801e40c31352136bc70ffd2e2fa5865a9e8caa3/media/poster-en.png) · [Chinese quiz cards](https://raw.githubusercontent.com/SiriZhao/code-trail/5801e40c31352136bc70ffd2e2fa5865a9e8caa3/media/cards-zh.pdf)

## Coming back tomorrow?

Return to the [study desk](https://sirizhao.github.io/code-trail/?lang=en) to pick up where you left off, or open [Mistakes](https://sirizhao.github.io/code-trail/?lang=en#/review?tab=mistakes) to retry a question. Export your progress in Settings before switching devices. Keep your records, code and personal details private.

<a href="https://sirizhao.github.io/code-trail/?lang=en"><img src="https://raw.githubusercontent.com/SiriZhao/code-trail/5801e40c31352136bc70ffd2e2fa5865a9e8caa3/media/home-en.png" width="100%" alt="Course progress, exam practice and algorithms on the study desk"></a>

[Pick another subject](https://sirizhao.github.io/code-trail/learn/en/) · [Start your first week](https://sirizhao.github.io/code-trail/?lang=en#/plans/first-week?language=python) · [Get the app and print materials](https://github.com/SiriZhao/code-trail/blob/showcase/README.md)

[Beginner guides](https://github.com/SiriZhao/code-trail/blob/showcase/guides/en/index.md) · [Run a classroom activity](https://github.com/SiriZhao/code-trail/blob/showcase/guides/en/teach.md)
