---
name: jobsearch-prepare-application
description: Draft what a shortlisted pipeline entry needs to apply, a tailored resume and an answer to every form question, and take it to ready. Use when an entry is shortlisted, or the user asks to prepare an application.
---

# Prepare application

First run `uv run ${HERMES_SKILL_DIR}/../jobsearch-init/scripts/preflight.py`, unless it already passed in this session. On any problem, stop and give the user its `problems` as they are.

The entry ends at `ready`, and the jobsearch-apply skill sends it. Reading a form never sends it, on LinkedIn or anywhere else.

1. Read the pipeline entry, its posting in `market/<track>/postings/`, the dossier in `employers/`, the family's section of `market/<track>/report.md`, `criteria.md` and `profile/`.
2. An entry without `apply`, or `external` without `apply_url`, takes `apply` from `apply.type` and an external `apply_url` from `apply.url` in one `get_job_apply_url` call. `applied` ends the run, and so does `closed` without a live repost, found as jobsearch-research-employer says: report it. `unknown` on an open external posting is a tool failure, as SOUL.md says.
3. Tailor `applications/<entry>/resume.yaml` and export its PDF with the jobsearch-resume skill. When the export refuses a second page, cut the line that matters least for this posting and retry.
4. Read the form's questions:
   - `easy_apply`: one `get_easy_apply_form` call. With `form.complete: false`, read the rest by walking the form with `submit_easy_apply` dry runs (no `confirm_submit`): answer the field it stopped on, and each refusal names the next unanswered field, until the walk returns `form.complete: true`. LinkedIn leaves the mobile phone empty on the contact step, so the walk answers it from `profile/about.md`. Every dry run writes to the account: LinkedIn keeps the answers and preselects an uploaded resume next time.
   - `external`: use `${HERMES_SKILL_DIR}/../jobsearch-init/scripts/atsfill` for all atsfill commands. Run `atsfill read <apply_url>`. Record each field's `id` in `answers.md`. Follow `shown_when`, `required_when` and the first matching `option_sets` entry. A `prefilled` value satisfies a requirement. A page `default` alone doesn't. Answer at most one field per `one_of` group, exactly one if required and still unanswered. Hand off a required `unfillable` field only when no prefill or alternative satisfies it.
   - Write `answers.json`. Omit unchanged fields. Use a list for `multi_choice` (an empty list clears it), `YYYY-MM-DD` for dates and absolute paths for files. Dry-run with `atsfill fill <apply_url> --answers answers.json` until `ready`. Report any `warnings`. A `login_required` or `profile_incomplete` goes to the user with the command its reason names.
   - atsfill `unsupported`: read the page with the built-in browser, following a job page's apply button to the form. Read label, type, required, options and character limits, stop at a captcha challenge, and never type into it. This form goes to the user. A form behind an account is `Form: account required`.
   - atsfill's `posting_gone`, or an apply link that ends on a 404 or "no longer available" page, means the posting is gone: set `closed` and close it out as `archive/README.md` says.
   - What no tool could read, the user opens or pastes.
5. Write `answers.md` as `applications/README.md` says, from `profile/` and the standing answers in `criteria.md`. Answer every question, including the ones nothing covers, since the send composes nothing of its own. A question that needs the user's call is answered with a proposal and the entry takes `ball: user` with that question under `## Next action`.
6. Set `ready` with its `history` line and `updated`, and add an Activity line naming the PDF and the renderer from `cratecv --version`. A form atsfill doesn't support, or an autonomy level of `off` for its kind, makes it the user's (`ball: user`).
7. Report the requirement gaps, the answers resting on a judgment call, and which lines to check first.
