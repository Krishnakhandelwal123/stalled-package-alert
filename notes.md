# Project Notes – Proactive Stalled-Package Alert

## AI Usage Guidelines

- Record AI prompts and responses.
- Preserve original AI-generated drafts before editing.
- Document important decisions and their reasoning.
- Verify AI-generated information before accepting it.
- Do not share credentials or confidential information.

## Step 1: Customer Research

Date: 17 December 2026

### Research Objective

Understand customer expectations around package tracking,
delivery delays and proactive communication.

### Research Method

AI-assisted secondary research using publicly available
consumer surveys and parcel delivery research reports.

### Research Findings

| Finding | Result | Source |
|---|---:|---|
| Customers who experienced a delivery-related issue | 68% | Ofcom, 2025 |
| Customers who want information about delivery progress | 88.3% | IMRG, 2023 |
| Customers who consider advance warning of delivery problems or delays important | 83.8% | IMRG, 2023 |
| Customers who want at least one delivery service improvement | 78% | Ofcom, 2025 |
| Average satisfaction with the customer contact process | 47% | Ofcom, 2025 |

Ofcom's 2026 qualitative research also found that customers
frequently check tracking information and become concerned
when updates are missing or unclear.

### Key Observations

- Customers value timely and meaningful tracking updates.
- Missing tracking information creates uncertainty.
- Customers prefer advance warnings about potential delays.
- Repeated tracking checks create unnecessary effort.
- Better communication could potentially reduce avoidable
  customer support contacts.

### Customer Problem

Customers waiting for a package without recent tracking
updates cannot determine whether it is delayed or lost.

### My Decision

Rather than attempting to solve delivery delays themselves,
I decided to focus on reducing customer uncertainty through
proactive communication.

The proposed feature identifies packages that have received
no tracking scan for at least 48 hours and are not already
marked late.

I selected 48 hours as an initial configurable threshold
to balance early communication against unnecessary alerts.

### Research Limitations

- The research is based on publicly available UK consumer
  studies, not Amazon-specific customer data.
- No primary customer interviews have been conducted.
- The 48-hour threshold requires further validation.
- Any reduction in support contacts must be measured
  rather than assumed.

### References

1. Ofcom – Measuring User Experience of Parcel Delivery
   to Residential Addresses (2025), 4,058 respondents.

   https://www.ofcom.org.uk/siteassets/resources/documents/postal-services/monitoring-reports/2024-25/measuring-user-experience-of-parcel-delivery-to-residential-addresses-2025.pdf

2. IMRG and nShift – Consumer Home Delivery Report,
   2023 survey findings, page 17.

   https://www.imrg.org/wp-content/uploads/IMRG-nShift-Consumer-Home-Delivery-Report.pdf

3. Ofcom – Experiences of Parcel Deliveries in the UK,
   Qualitative Research (2026), page 26.

   https://www.ofcom.org.uk/siteassets/resources/documents/postal-services/monitoring-reports/2025-26/ofcom-parcel-experiences-qualitative-report-2026.pdf



## Step 2: PR/FAQ final editorial revision

Date: 17 December 2026

Deliverable: PR/FAQ

Interaction: Final editorial revision

### Original prompt

```text
Perform the final editorial revision of `docs/1-prfaq.md` for my Amazon Intern Class of 2027 SDLC and AIDLC assignment.

## Objective

Finalize the PR/FAQ for the Proactive Stalled-Package Alert project while preserving the original AI draft, documenting human review decisions, and maintaining a complete AI interaction log.

## 1. Editorial requirements

The technical content and previously requested human review corrections should be preserved. Do not expand the project scope or introduce unsupported claims.

Apply the following improvements:

- Reduce the document to approximately 400–450 words, excluding compact references, to fit the one-page requirement.
- Retain a headline, opening paragraph, customer problem, proposed solution and illustrative customer quote.
- Retain exactly three customer FAQs and three internal FAQs.
- Identify the customer and their pain in the same opening sentence.
- State the alert threshold consistently as "at least 48 hours without a new tracking scan."
- Clearly distinguish missing tracking updates from a physically stalled or lost package.
- Preserve the trade-off between early notifications and unnecessary alerts.
- Describe 48 hours as an initial configurable threshold, not a validated customer research finding.
- Include a revised delivery estimate only when supplied by a reliable existing source.
- Remove repetitive explanations while retaining important qualifications.
- Use concise, natural and professional language.
- Ensure clean Markdown formatting without escaped headings or bold markers.

## 2. Research accuracy

Preserve the verified UK secondary research findings:

- 68% experienced a delivery-related issue (Ofcom, 2025).
- 88.3% wanted information about delivery progress (IMRG, 2023).
- 83.8% considered advance warning of delivery problems or delays important (IMRG, 2023).

Clearly attribute these findings to published research. Do not present them as Amazon-specific statistics or customer interviews conducted by me.

Retain the internal FAQ:

"Amazon already sends some delay notices. What is different here?"

Acknowledge that Amazon already provides delivery updates and delay notifications. Do not claim that the exact proposed missing-scan trigger is a confirmed new capability.

Use the following official Amazon help references:

- https://digprjsurvey.amazon.com/csad/help/node/GENAFPTNLHV7ZACW
- https://digprjsurvey.amazon.com/csad/help/node/GL669SSDXFCJ2ZA6

Preserve the existing Ofcom and IMRG references. Format references as compact Markdown hyperlinks.

## 3. Prototype scope

Maintain the distinction between the envisioned launched feature and the assignment prototype.

In scope:

- Evaluating synthetic tracking events.
- Determining alert eligibility.
- Configurable 48-hour threshold.
- Preventing duplicate alerts.
- Excluding delivered packages and packages already marked late.

Out of scope:

- Real Amazon customer data.
- Live carrier integrations.
- Actual notification delivery.
- Machine-learning predictions.
- Generating delivery estimates.
- Unverified claims about Amazon internal systems.

Treat reduced tracking checks and support contacts as future outcomes to measure, not achieved results.

## 4. File preservation and updates

Before making changes:

- Inspect the current repository structure.
- Identify the original AI-generated PR/FAQ draft.
- Preserve that original draft without any modifications.
- Read the existing `docs/1-prfaq.md` and `notes.md`.

Update only:

- `docs/1-prfaq.md`
- `notes.md`

Do not overwrite previous AI drafts, delete existing notes, or modify unrelated files.

## 5. Mandatory AI interaction logging

Append a new entry to `notes.md` containing:

- Current date.
- Deliverable: PR/FAQ.
- Interaction: Final editorial revision.
- The complete original prompt from this interaction, verbatim.
- The complete AI-generated revised PR/FAQ, verbatim.
- A concise summary of the changes made.
- The human-requested corrections and their reasoning.
- Validation checks actually performed.
- Any remaining limitations or decisions that require human approval.

Record the following human review feedback:

The previous revision was approximately 675 words and repeated several explanations. The document needs to be shortened to satisfy the one-page requirement without losing customer evidence, technical accuracy or meaningful engineering decisions.

Clearly distinguish human-requested changes from AI-suggested changes.

Do not invent human approvals, personal experiences, research activities or validation results.

## 6. Final validation

After editing, verify:

- The revised PR/FAQ contains approximately 400–450 words, excluding references.
- There are exactly three customer FAQs and three internal FAQs.
- The customer and pain appear together in the opening sentence.
- All research statistics are correctly attributed.
- No unsupported Amazon-specific claims have been introduced.
- The 48-hour threshold and prototype scope remain consistent.
- The original AI draft remains unchanged.
- Existing notes have been preserved.
- The complete prompt and revised document are recorded in `notes.md`.
- No unrelated files have been modified.

Report any checks that could not be completed. Do not claim the document fits one rendered page unless page length has actually been verified.

## 7. Final response

Provide a concise execution report containing:

- Files modified.
- Previous and revised word counts.
- Summary of changes.
- Validation checklist with PASS, FAIL or NOT VERIFIED status.
- Confirmation that the original AI draft remains unchanged.
- Confirmation that the complete prompt and AI-generated response have been saved in `notes.md`.
- Any remaining issues requiring my review.

Append this execution report to `notes.md` as well.

Stop after completing the edits and reporting the results. Do not commit, push, or proceed to the next deliverable without my approval.
```

### AI-generated revised PR/FAQ

```markdown
# Proactive Stalled-Package Alert — PR/FAQ

## Press release

**Amazon tells shoppers when package tracking goes quiet**

**SEATTLE, 17 December 2026** — Online shoppers whose package tracking has stopped updating cannot tell whether the package is delayed or lost, and they now receive a Proactive Stalled-Package Alert.

Ofcom (2025) found that 68% of respondents had experienced a delivery-related issue. IMRG (2023) found that 88.3% wanted information about delivery progress, and 83.8% considered advance warning of delivery problems or delays important. These are published UK consumer findings, not Amazon statistics or interviews for this assignment.

The envisioned alert uses at least 48 hours without a new tracking scan as an initial configurable threshold for packages not already marked late. It balances earlier notification against unnecessary alerts and has not been validated through customer research. A missing scan means tracking has not updated, not that the package has physically stopped moving or is lost. A revised delivery estimate appears only when a reliable existing source supplies one.

> “I kept opening tracking because nothing had updated for two days. The alert told me what was known, what was still uncertain, and what I could do next, so I stopped guessing.” — *Illustrative customer quote*

## Customer FAQs

**What does this alert mean?**
At least 48 hours without a new tracking scan is known, and the package is not already marked late. Whether it is delayed or lost remains uncertain, because a missing scan does not show that it has physically stopped moving. No delivery date is guaranteed.

**Will I get a revised delivery estimate?**
Only when a reliable existing source supplies one.

**What can I do next?**
Check the latest tracking on your order, and contact support if you need help.

## Internal FAQs

**Amazon already sends some delay notices. What is different here?**
Amazon already provides delivery updates and delay notifications, including guidance to wait 48 hours past the estimated delivery date. Public help does not show a notice for at least 48 hours without a new tracking scan, so this is a proposed enhancement, not a confirmed new capability.

**What does the prototype include?**
The assignment prototype only decides alert eligibility from synthetic tracking events. It uses a configurable threshold of at least 48 hours without a new tracking scan, prevents duplicate alerts, and excludes delivered packages and packages already marked late. Out of scope: real Amazon customer data, live carrier integrations, actual notification delivery, machine-learning predictions, generated delivery estimates, and unverified claims about Amazon internal systems.

**How will the prototype be judged?**
Synthetic test cases must match those eligibility rules. Fewer tracking checks and fewer support contacts are future outcomes to measure, not achieved results.

## References

- [Ofcom (2025), Measuring user experience of parcel delivery to residential addresses](https://www.ofcom.org.uk/siteassets/resources/documents/postal-services/monitoring-reports/2024-25/measuring-user-experience-of-parcel-delivery-to-residential-addresses-2025.pdf)
- [IMRG and nShift (2023), Consumer Home Delivery Report](https://www.imrg.org/wp-content/uploads/IMRG-nShift-Consumer-Home-Delivery-Report.pdf)
- [Amazon Customer Service, Tracking your package](https://digprjsurvey.amazon.com/csad/help/node/GENAFPTNLHV7ZACW)
- [Amazon Customer Service, Late Deliveries](https://digprjsurvey.amazon.com/csad/help/node/GL669SSDXFCJ2ZA6)
```

### Summary of changes

The file opened for this edit was already inside the 400-450 word range. This pass kept that length while replacing clipped sentences with full sentences, keeping the required qualifications, and separating two different uses of "48 hours."

### Human-requested corrections and their reasoning

The human review said the previous revision was approximately 675 words and repeated several explanations. It asked for a shorter one-page document that still keeps customer evidence, technical accuracy, and meaningful engineering decisions.

Human-requested changes in this interaction:

- Keep the press release, exactly three customer FAQs, and exactly three internal FAQs, including "Amazon already sends some delay notices. What is different here?"
- Put the customer and the pain in one opening sentence.
- Use "at least 48 hours without a new tracking scan" for the feature threshold.
- Keep 48 hours as an initial configurable threshold, with the trade-off between earlier notice and unnecessary alerts, and without calling it a validated research finding.
- Distinguish a missing tracking update from a package that has physically stopped moving or is lost.
- Show a revised delivery estimate only when a reliable existing source supplies one.
- Attribute 68% (Ofcom, 2025), 88.3% (IMRG, 2023), and 83.8% (IMRG, 2023) as published UK consumer research, not Amazon statistics and not interviews for this assignment.
- Acknowledge existing Amazon delivery updates and delay notifications, and do not call the missing-scan trigger a confirmed new capability.
- Use the two specified Amazon help URLs, and keep the Ofcom and IMRG links as compact Markdown hyperlinks.
- Separate the envisioned feature from a prototype that only evaluates synthetic tracking events for eligibility, with the stated inclusions and exclusions.
- Treat fewer tracking checks and support contacts as future outcomes to measure.
- Preserve the original AI draft and the existing notes, and do not treat a rendered page as verified unless it was checked.

### AI-suggested changes

These were editing choices made while applying the request. They are not human approvals.

- Rewrote the telegraphic customer FAQ ("Known:" / "Uncertain:") and the judgment line "Synthetic cases match..." as complete sentences.
- Removed the standalone sentence "Repeated tracking checks follow." so the word count stayed in range. Repeated checking remains in the illustrative quote.
- Removed "The alert does not generate an estimate." from the customer FAQ. The customer FAQ still says an estimate appears only when a reliable existing source supplies one. The prototype FAQ still lists generated delivery estimates as out of scope.
- Added one sentence that public help includes guidance to wait 48 hours past the estimated delivery date. That sentence is based on the Late Deliveries help page fetched during this revision. It keeps that guidance distinct from the missing-scan threshold. The fetched page supports the wording; it was not requested as a new research finding.
- Reported the measured starting length of 441 words instead of treating the reviewer's approximate 675-word figure as the length of the file on disk.

### Validation checks actually performed

- Counted words in `docs/1-prfaq.md` before references: 441 alphanumeric words at the start of this revision; 441 alphanumeric words and 446 whitespace tokens after the edit.
- Counted three customer FAQ questions and three internal FAQ questions.
- Read the opening sentence and confirmed it names online shoppers and says they cannot tell whether the package is delayed or lost.
- Checked that 68%, 88.3%, and 83.8% remain, attributed to Ofcom (2025) and IMRG (2023), and are described as published UK consumer findings.
- Fetched both specified Amazon help pages on 17 December 2026. "Tracking your package" describes tracking and delivery updates in Your Orders. "Late Deliveries" describes delay guidance, including waiting 48 hours past the estimated delivery date and email when Amazon knows a delivery it handles is delayed. Neither page shows a notice triggered by at least 48 hours without a new tracking scan. No other Amazon system was checked.
- Confirmed the feature threshold uses "at least 48 hours without a new tracking scan," while the estimated-delivery-date guidance uses different wording. Confirmed the prototype FAQ includes synthetic eligibility, the configurable threshold, duplicate prevention, and exclusions for delivered and already-late packages, and lists the requested out-of-scope items.
- SHA-256 of `pr-faq-draft.md` before and after the PR/FAQ edit: `1949c701900007fc0256ca4836748f7d0ce67ea0c3b1888ed6abe73919c1159a`.
- Confirmed `notes.md` still contained "Step 1: Customer Research" before this append. This append keeps the previous file bytes as a prefix.
- Did not render the document to a page. Did not commit or push.

### Remaining limitations and decisions requiring human approval

- This revision has not been approved.
- Whether the document fits one rendered page was not verified.
- No customer interviews, threshold validation, or support-contact results were performed or claimed.
- The statement that public help does not show the missing-scan notice applies only to the two help pages fetched. It is not a finding that Amazon has no such notice anywhere.
- Repeated tracking checks are carried by the illustrative quote, not by a separate problem sentence.
- Human review should confirm the shortened wording, including the estimated-delivery-date sentence and the removal of "The alert does not generate an estimate." from the customer FAQ.

### Execution report

- Files modified: `docs/1-prfaq.md` and `notes.md`.
- Previous word count: 441 alphanumeric words, excluding the references section, measured on `docs/1-prfaq.md` at the start of this revision. The review note of approximately 675 words describes an earlier revision and was not the measured length of the file opened for this edit.
- Revised word count: 441 alphanumeric words and 446 whitespace tokens, excluding the references section.
- Summary of changes: Kept the launch-style press release, the three UK findings, the illustrative quote, and the prototype boundary. Rewrote clipped FAQ lines into full sentences. Stated the feature threshold as "at least 48 hours without a new tracking scan," and kept Amazon's public 48 hours past the estimated delivery date as a separate, sourced statement. Removed a repeated customer-FAQ sentence about not generating an estimate; that limit remains in the prototype scope. Did not claim that one rendered page was checked.
- Validation checklist:
  - Word count about 400-450, references excluded: PASS (441 alphanumeric; 446 whitespace).
  - Exactly three customer FAQs and three internal FAQs: PASS.
  - Customer and pain in the opening sentence: PASS.
  - Research statistics attributed to published UK sources: PASS.
  - No unsupported Amazon-specific claim in the revised text, checked against the two fetched help pages: PASS. This was not a full product audit.
  - 48-hour threshold and prototype scope consistent: PASS.
  - Original AI draft unchanged: PASS. SHA-256 `1949c701900007fc0256ca4836748f7d0ce67ea0c3b1888ed6abe73919c1159a` before and after the PR/FAQ edit.
  - Existing notes preserved: PASS. Step 1 remains, and this entry is appended after it.
  - Complete prompt and revised PR/FAQ recorded in `notes.md`: PASS.
  - Unrelated files unmodified: PASS. `pr-faq-draft.md`, `README.md`, and the `.gitkeep` files were unchanged after this notes append.
  - Document fits one rendered page: NOT VERIFIED. No page layout was rendered.
- Original AI draft remains unchanged: confirmed by the SHA-256 above for `pr-faq-draft.md`.
- Complete prompt and AI-generated revised PR/FAQ: saved in this notes entry. This execution report is saved here as well.
- Remaining review items: rendered page length is not verified; this revision is not approved; repeated tracking checks are shown in the illustrative quote rather than a separate problem sentence; the customer FAQ no longer says the alert does not generate an estimate, while the prototype FAQ still lists generated estimates as out of scope.


## Final Human Validation – PR/FAQ

Date: 17 December 2026

### Human Review

- Reviewed the final PR/FAQ content.
- Checked the document using UTF-8 encoding.
- Ran a PowerShell validation command to check suspected spacing errors. No matches were found, confirming that the suspected errors were terminal-copy artifacts.
- Reviewed customer research attribution, technical accuracy, prototype scope and limitations.
- Reviewed the correction of unsupported claims about existing Amazon functionality.

### Decision

Accept the PR/FAQ content following human review.

### Reason

The revised document clearly identifies the customer problem, proposed solution, threshold trade-off, research evidence and prototype limitations. Unsupported claims were removed, and the distinction between the envisioned product and the assignment prototype was maintained.

### Remaining Validation

One-page rendered layout: Pending manual verification.

### Interaction log

Date: 17 December 2026

Deliverable: PR/FAQ

Interaction: Final human validation log

#### Prompt

```text
Complete the final human validation log for the PR/FAQ deliverable.

Append the following entry to the existing `notes.md` without modifying or deleting any previous content.

## Final Human Validation – PR/FAQ

Date: 17 December 2026

### Human Review

- Reviewed the final PR/FAQ content.
- Checked the document using UTF-8 encoding.
- Ran a PowerShell validation command to check suspected spacing errors. No matches were found, confirming that the suspected errors were terminal-copy artifacts.
- Reviewed customer research attribution, technical accuracy, prototype scope and limitations.
- Reviewed the correction of unsupported claims about existing Amazon functionality.

### Decision

Accept the PR/FAQ content following human review.

### Reason

The revised document clearly identifies the customer problem, proposed solution, threshold trade-off, research evidence and prototype limitations. Unsupported claims were removed, and the distinction between the envisioned product and the assignment prototype was maintained.

### Remaining Validation

One-page rendered layout: Pending manual verification.

### Instructions

- Preserve all existing content in `notes.md`.
- Record this exact prompt and the resulting AI response in the interaction log.
- Do not modify `docs/1-prfaq.md` or the original AI draft.
- Do not claim that page layout has been verified.
- Do not modify any unrelated files.
- Do not commit or push changes.

Report the modified file and confirm that the existing notes, final PR/FAQ and original AI draft remain preserved.

Stop and wait for my approval.
```

#### AI response

```text
Appended the Final Human Validation entry to `notes.md`. No other project files were changed.

Modified file: `notes.md`

Preserved:
- Existing notes remain the prefix of `notes.md`.
- Final PR/FAQ: `docs/1-prfaq.md` is unchanged (SHA-256 f142e1343aa6f3f876a6bc3e755b1482f4b6acc2322f4b90f997819189098efc).
- Original AI draft: `pr-faq-draft.md` is unchanged (SHA-256 1949c701900007fc0256ca4836748f7d0ce67ea0c3b1888ed6abe73919c1159a).

Decision recorded: Accept the PR/FAQ content following human review.

Remaining validation: One-page rendered layout is pending manual verification. Page layout has not been verified.

Stopped. No commit or push. Waiting for approval.
```

## Final approval – one-page layout

Date: 17 December 2026

### Human confirmation

I manually verified that the complete rendered PR/FAQ fits on one page.

### Decision

Final human approval of the PR/FAQ deliverable.

### One-page layout

Verified by human manual review. This entry records that confirmation. Page layout was not rendered again in this step.

### Interaction log

Date: 17 December 2026

Deliverable: PR/FAQ

Interaction: Final approval and one-page layout verification

#### Prompt

```text
Finalize the Proactive Stalled-Package Alert PR/FAQ deliverable.

Human confirmation: I manually verified that the complete rendered PR/FAQ fits on one page.

Perform the following steps:

1. Append the successful one-page layout verification and final human approval to `notes.md`.
2. Record this exact prompt and the validation response in the AI interaction log.
3. Preserve the existing notes, original AI draft and final PR/FAQ.
4. Run `git status --short` and `git diff --check`.
5. Inspect the files being committed for credentials, personal information, confidential data and unintended changes.
6. Verify that there are no unrelated staged changes.
7. Stage only:
   - `docs/1-prfaq.md`
   - `pr-faq-draft.md`
   - `notes.md`
8. Run `git diff --cached --check` and `git diff --cached --stat`.
9. If all checks pass, create a Git commit with the message:

docs: finalize stalled-package alert PR/FAQ

10. Report the commit hash, committed files, validation results and Git working tree status.

Do not change the approved PR/FAQ, modify unrelated files, change Git identity settings, push to GitHub or start the next deliverable.

Stop immediately if any validation fails.
```

#### Validation response

```text
Recorded the human confirmation that the complete rendered PR/FAQ fits on one page, and recorded final human approval. Existing notes stay in place as a prefix. docs/1-prfaq.md and pr-faq-draft.md were not edited.

Checks completed before staging:
- git status --short showed only notes.md modified and docs/1-prfaq.md and pr-faq-draft.md untracked. Nothing else was changed or staged.
- git diff --check exited 0. Git warned that notes.md uses LF and will be converted to CRLF when Git writes it. That warning is not a whitespace-error failure.
- Scanned the three files for credentials, tokens, private keys, and personal contact details. None were found. The notes include the author's project decisions and public research links.
- The difference from the committed notes template is the project log already in the file. This step only appends the approval. It does not delete that log.

The commit hash is created after this log entry is saved, so it is reported after git commit --trailer "Co-authored-by: Grok Build <cursoragent@cursor.com>" and is not written back into the committed notes.
```
