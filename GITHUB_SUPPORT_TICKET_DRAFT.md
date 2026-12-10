# GITHUB SUPPORT TICKET — DRAFT (owner submits; do not paste secret values)

Submit at: https://support.github.com/contact — sign in as the repo
owner (vidovizio), category: "Sensitive data / content removal" or the
closest privacy option. Suggested text:

---

Subject: Request to purge unreachable commit object and cached views
after history rewrite — vidovizio/general-bug-bounty-integration-report

Hello GitHub Support,

I rewrote the history of my repository
vidovizio/general-bug-bounty-integration-report with git filter-repo
and force-pushed, to remove a file that had been committed by mistake:

- File: phase5-execution-r1/verify/GET_rest_memories.json
- Original (now unreachable) commit:
  cfeeb2fac4e21ffbe82173f6fc1db3c66bbadac4
- Data types involved (values intentionally NOT included in this
  ticket): an email address, an MD5 password hash, and an application
  token belonging to a seeded demo account of the OWASP Juice Shop
  training application, embedded in a test-evidence JSON file.

The commit is no longer reachable from any branch, tag, or ref, and a
fresh clone does not contain the object. However, the old commit is
still served when its SHA is requested directly (commit page / raw
URL), which I understand is expected until GitHub purges unreachable
objects and cached views.

Please permanently delete the unreachable object(s) from that commit
(and any cached views of the file above at that SHA) from GitHub's
storage.

Current main HEAD after the rewrite:
eae809d2e209213ed3f9d13e373e4f67f60d93e4

Thank you.

---

Notes for the owner (not part of the ticket):
- Do NOT paste the email, hash, or token values into the ticket.
- GitHub's docs on sensitive-data removal state that after a rewrite,
  contacting Support is the route to clear server-side copies/caches;
  until they act, direct-SHA access may keep working.
- After Support confirms, re-check: open
  https://github.com/vidovizio/general-bug-bounty-integration-report/commit/cfeeb2fac4e21ffbe82173f6fc1db3c66bbadac4
  — it should return 404. Tell Muse the result so the verification
  record can be closed.
