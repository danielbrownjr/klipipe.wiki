# Contributing

For code, use the production repository. Clone with SSH, pick the baseline that reproduces the issue and inspect the project instructions before running checks.

```bash
git clone git@github.com:danielbrownjr/klipipe.git
cd klipipe
git status --short --branch
```

For a documentation fix, use a separate wiki checkout. From the parent directory where you want the wiki workspace, run the following if you do not already have one.

```bash
git clone git@github.com:danielbrownjr/klipipe.wiki.git
cd klipipe.wiki
git status --short --branch
```

Include the affected page, exact release or source SHA, and the smallest example that demonstrates the correction. Keep public contributions free of secrets and printer identifiers. For local wiki checks and review, use [Documentation Maintenance](Documentation-Maintenance). File ordinary issues in the [project issue tracker](https://github.com/danielbrownjr/klipipe/issues).
