# Profile updates

The scheduled feed job prepares a proposed-profile artifact without committing.
Download README.md from that run, compare it with the current profile and review
every changed line, including links, markup and any changes outside the feed
markers. The checker rejects changes outside those markers, duplicate or external
article links, and unexpected title or description markup. A missing description
uses a short fallback. A rejected proposal needs manual review before retrying.
Calculate the SHA-256 digest on the exact reviewed bytes, for example
with `sha256sum README.md`, and compare it with the run summary.

To publish an approved change, dispatch Latest Blog Posts on main with the
lowercase SHA-256 in approved_sha256. Leaving it blank only prepares a preview.
The job regenerates the proposal. If the bytes changed in the meantime, review
the new proposal separately. Normal push protections still apply.

The contribution art job assumes an existing output branch. Only its publish
job can commit changes to the two expected SVG paths. Neither workflow forces
a branch update. Contribution art publication jobs are serialized.

Run the offline checks from the root with
`python3 -B -m unittest discover -s .github -p test_profile.py` and
`python3 -B .github/check_profile.py README.md`.
