# Contributing to simple-vm-manager-rpm

Thanks for helping. A few rules keep pull requests easy to merge.

This repository only packages Simple VM Manager. Changes to the application
itself belong in the
[author's repository](https://github.com/jpaferreira-git/simple-vm-manager).

## Reporting a bug or asking for a feature

Open an issue and pick **Bug report** or **Feature request**. Fill in the
version and output sections; they are usually what a fix depends on.

## Open pull requests against `dev`, not `main`

All work lands on `dev` first. `main` only receives `dev` through a pull
request, and after that `dev` is moved forward to match `main` automatically. A
pull request merged straight into `main` breaks that step when `dev` holds other
work, so it will be retargeted to `dev` before it is merged.

When you open the pull request, set **base** to `dev`. If you already opened
it against `main`, click **Edit** next to the title and change the base branch.

Start your branch from the current `dev`:

```bash
git fetch origin
git switch -c my-fix origin/dev
```

## Before you open it

Build and install the package on Fedora, from the repository's folder. The
files end up in `~/rpmbuild`:

```bash
sudo dnf install rpm-build rpmdevtools 'dnf5-command(builddep)'
spectool -g -R simple-vm-manager.spec
sudo dnf builddep simple-vm-manager.spec
rpmbuild -ba simple-vm-manager.spec
sudo dnf install ~/rpmbuild/RPMS/*/simple-vm-manager-*.rpm
```

CI does the same on Fedora 44 and 45, for x86_64 and aarch64.

- Add changes that users of the package notice to the **Unreleased** section of
  [CHANGELOG.md](CHANGELOG.md), in the style of the entries already there.
- Keep one change per pull request. If a fix closes an issue, write
  `Fixes #<number>` in the description.

## Releases

A release has the version set as `app_version` at the top of
`simple-vm-manager.spec`. To release a newer version of the application, change
it on `dev` first and merge `dev` into `main`.

1. On GitHub: **Actions → Release → Run workflow**, branch `main`. The title is
   `v` and the version, such as `v1.33.0`; any other title stops the run.
2. The workflow builds and installs every package, then makes a **draft** release
   with the files and `SHA256SUMS`.
3. Check the draft and publish it. Publishing creates the tag.

A version that is already published is never changed. Running the workflow again
before publishing replaces the files in the draft and keeps its notes.
