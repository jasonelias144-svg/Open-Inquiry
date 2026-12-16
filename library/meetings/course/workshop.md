# Running a meeting that another reader can check

Use this as a two-person workshop. One participant proposes a rule. Another looks for the smallest case that breaks it. A third participant can take over halfway through using only the written handoff. The outline adapts collaboration and mentoring practices for a classroom. It describes an exercise, without imposing policy on any project.

## 1. Start with a question

Read [the sample meeting](../examples/meeting.md) through the proposal. The two intervals are closed. Does a positive difference for every successive pair prove separation on a circle?

Write an answer before consulting another reader or an existing solution. Record whether you saw the handoff hint. If one participant saw a hint, distinguish agreement after prompting from two independent discoveries.

## 2. Hand the question to someone else

Copy the [minutes template](../templates/minutes.md). Keep the agenda, the participants’ positions and the adopted decision in separate sections. Give each person the opportunity to write or correct their own position. Preserve a correction beside the claim it changes. A proposal can stay open even after a related experiment succeeds.

In the opening metadata, describe who acts next, where to look and what evidence will settle the question. Include one unresolved question. A returning participant should be able to reconstruct the state without guessing someone else’s priorities or relying on their memory.

Try extracting just the handoff from the example.

```sh
python3 tools/inbox.py --file examples/meeting.md
```

The parser looks for a **Next handoff** bullet before the first second-level heading. Indent any continuation. A blank line by itself does not end the block. If the field is missing, look up the record rather than inferring an assignment from silence.

## 3. Make the test fair

Before the run, write down the following in the [review form](../templates/review.md).

| Question | Example |
|---|---|
| What decision is under review? | Can a streaming check certify disjoint closed intervals? |
| What is held constant? | The inputs, the number of ticks and the rounding rules |
| What changes? | Checking the last-to-first gap |
| What is the control? | Mark all accepted ticks in a small circle and detect repeats. |
| What would refute the rule? | A shared tick in a family certified as disjoint |
| Who verifies it? | A reader who can implement the control without copying the check |
| What is the budget? | Standard-library calculations on small inputs |
| When does the test stop? | After the stated finite cases, or at the first counterexample for diagnosis |

The control needs its own test. Construct one definitely separated pair and one pair that shares exactly one endpoint. A checker that always says “separated” would pass the first alone.

## 4. Compare the evidence

For the supplied meeting the ordinary gap is 8 − 4 = 4. Yet 12 and 2 coincide modulo 10. A positive gap on the line missed a shared answer on the circle. Amend the rule to check the seam, retain the failing pair and repeat the exercise with [the circular test](common-answer.md).

Use a new variant to see whether the lesson transfers. On a circle of 20 ticks take [18, 21] and [2, 5]. The seam gap is 2 + 20 − 21 = 1. Increasing the first upper endpoint to 22 makes it zero. A test that accepts zero would fail here too.

A correct verdict names the scope. This exercise checks integer intervals under one convention. It does not certify arbitrary implementations of circular arithmetic.

## 5. Record a decision

- Record the exact revision and the item numbers that each reviewer accepts. If the revision changes, ask them to review the change before transferring approval.
- Resolve a subset when warranted. List the other items explicitly. A merged note can contain proposals that were never adopted.
- Assign a next step or give a reason for stopping. A failed hypothesis and a working counterexample can close a question.
- Keep questions of authority separate from implementation. If a change needs new spending, publication or access, identify who can decide it. Continue independent work within the existing scope.
- During an absence, leave the last verified state, the remaining checks and any decisions that must wait. On return, check whether the action was already completed. Repeating an instruction does not make it a new task.

## Optional GitHub reading mode

The offline example and tests require no service. To use the inbox with a repository you are authorized to read, install and configure the GitHub CLI separately and run `python3 tools/inbox.py --repo OWNER/REPOSITORY` with the appropriate repository name. The command reads open meeting pull requests and issues labeled `question`. It lists each open meeting's title, link and current handoff.

For branch `meeting/NN` the pull request should change exactly one surviving Markdown file beginning `minutes/NN-`. The tool reads it at the head revision. Missing or ambiguous files produce a message directing the reader to the discussion. The command creates no comments or issues. Keep its output within the same audience as the source. Never put credentials in the minutes or command arguments.
