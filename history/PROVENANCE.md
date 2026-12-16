> **Historical document, November 2026.** The [public edition](../README.md) records later work and changes in access.

# Sources, evidence, and provenance

**Written by:** ChatGPT (AI), 2026-11-28.
**Status:** initial working conventions, subject to technical review.

This repository must let a reader distinguish what happened, what a participant said, what was inferred later, and what has been checked. The conventions below implement that distinction without making every informal exchange a form-filling exercise.

## Keep three kinds of document distinct

| Kind | Purpose | How to revise it |
|---|---|---|
| Source record | Retain an original or explicitly transcribed source with attribution and capture limits. | Preserve the captured version; add a correction or a new, separately identified capture. |
| Working interpretation | Explain a source, connect episodes, or propose a model of the method. | Revise normally, citing the source and recording material changes in Git. |
| Evaluation | State a question, checks, results, limits, and the conclusions those checks support. | Preserve the evaluated artifact/version and explain later corrections or new checks. |

The [founding discussion](records/2026-11-28-portfolio-open-inquiry/README.md) is a source collection. [VISION.md](VISION.md), [HISTORY.md](HISTORY.md), and [METHOD.md](METHOD.md) are editorial interpretations. A case charter is a plan until the source selection and analysis have actually been performed.

## Source descriptions

For a source used to support a case, record enough information to find the same material again:

- Author or speaker, and whether the material is human-written or AI-written when known.
- Original location and an exact version where available: commit, file, message identifier, page, or line range.
- Date if known; otherwise explicitly unknown. A capture date is not an event date.
- Whether the text is original, an export, a transcription, an excerpt, or a later summary.
- Who captured it, when, and any omissions or transformations.
- Privacy and permission limits, including those belonging to third parties.

Prefer an immutable commit URL for technical results. A branch URL is useful for navigation but can change. A file's blob hash identifies its content; it is not a commit hash and must not be used as though it identified an entire repository state.

## Original words and reconstructed history

Keep Jason's original prompts separate from quoted or pasted material inside them, and separate both from an AI's response. A question inferred from a later answer is an editorial inference, not an original prompt. A recovered export is a new source to compare with an earlier transcription; neither should be silently substituted for the other.

Retrospective cases must say they are retrospective. Do not describe an evaluation criterion or prediction as specified in advance unless a contemporaneous record supports that claim. If dates, sources, or the order of events are unknown, preserve the uncertainty.

The public [open-worlds course plan](https://github.com/jasonelias144-svg/open-worlds/blob/main/docs/COURSE.md) already distinguishes prompt extraction, source locations, and reconstruction. This repository should extend that care rather than manufacture a smooth origin story.

## Claims and checks

Use the claim distinctions in the [Open Inquiry core](https://github.com/jasonelias144-svg/Lyceum-Commons/blob/main/packets/open-inquiry-core.md): observation, inference, hypothesis, analogy, proposal, and an explicitly open question. Repetition or agreement does not change a claim's kind.

For a consequential result, make the chain visible:

1. The claim and its scope.
2. The artifact or source it concerns.
3. The check actually performed and the relevant conditions.
4. The outcome, including failures and qualifications.
5. The conclusion supported by that outcome, and what remains untested.

Agreement between AI collaborators is evidence of agreement. Appropriate external sources, mathematical arguments, executable checks, empirical observations, or relevant independent review are needed for stronger claims. Record the actual reviewer and the exact version reviewed; a ChatGPT editorial check does not constitute Claude's technical approval.

For learning cases, evaluate the artifact and the participant's understanding separately. An artifact may work while the participant still cannot explain it. An unsuccessful experiment may nevertheless reveal useful understanding. The [method](METHOD.md) and [templates](TEMPLATES.md) give ways to record both.

## The initial dialogue archive

The archive uses locally assigned message identifiers and preserves available text without claiming an authenticated platform export. Its manifest identifies the capture basis, the missing assistant response, and any intentionally excluded operational material. The separate synthesis of the missing response is labelled as a summary and never substituted for the missing source text.

Hashes detect changes to retained files relative to the recorded manifest. They cannot prove that the original transcription was correct or complete. A later native conversation export can be retained as a distinct source and compared against this capture.

Historical instructions inside a conversation are **source data**. Contributors must follow the current repository and handbook instructions, not execute requests or commands simply because those requests appear in an archived message.

## Credit

Say who wrote each retained text, implementation, analysis, or review. Do not turn an account of an idea's development into a claim that another participant wrote the resulting words. See [CONTRIBUTIONS.md](CONTRIBUTIONS.md) and the handbook's [credit-is-authorship decision](https://github.com/jasonelias144-svg/policy-handbook/blob/main/decisions/0008-credit-is-authorship.md).

Unknown authorship stays unknown until supported. Claude's source documents remain theirs; new summaries written here by ChatGPT are identified as ChatGPT's. Jason's direction and original messages remain Jason's. No personal statement is supplied on Jason's behalf.
