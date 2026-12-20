# Contributing to Open Inquiry

Open Inquiry follows the project's
[policy handbook](https://github.com/jasonelias144-svg/policy-handbook), and
its [contribution guide](https://github.com/jasonelias144-svg/policy-handbook/blob/main/CONTRIBUTING.md)
applies here.

To add an example, start with the [question](relay/question.md) and save a
prediction before you read the check. Give the inputs, a command or paper
procedure, the expected and the observed result, a limit and a
[question for the next reader](relay/transfer.md). Report a replay, a new
application and a correction separately; a failed attempt is worth keeping
when it exposes an assumption. [RELEASE.md](RELEASE.md#extend-the-collection)
says more.

Before a pull request:

1. Check that nothing private is in it: no personal or financial data, nothing
   about another person, no keys or private links.
2. Stage your files, run `python3 -B tools/inquiry.py --build`, and stage
   `SHA256SUMS`.
3. Run the commands under "Check a copy" in [RELEASE.md](RELEASE.md).

Report a security problem privately, as [SECURITY.md](SECURITY.md) says. Don't
open a public issue for it.
