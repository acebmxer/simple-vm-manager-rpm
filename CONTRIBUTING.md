# Contributing to simple-vm-manager-rpm

Thanks for helping. A few rules keep pull requests easy to merge.

This repository only packages Simple VM Manager. Changes to the application
itself belong in the
[author's repository](https://github.com/jpaferreira-git/simple-vm-manager).

## Reporting a bug or asking for a feature

Open an issue and pick **Bug report** or **Feature request**. Fill in the
version and output sections; they are usually what a fix depends on.

## Opening a pull request

Pull requests go to `main`. Start your branch from the current `main`:

```bash
git fetch origin
git switch -c my-fix origin/main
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

CI does the same on Fedora 44 and 45, for x86_64 and aarch64, and checks that the
application opens.

- Add changes that users of the package notice to the **Unreleased** section of
  [CHANGELOG.md](CHANGELOG.md), in the style of the entries already there.
- Keep one change per pull request. If a fix closes an issue, write
  `Fixes #<number>` in the description.

## Releases

Releases are made by the **Release** workflow
(`.github/workflows/release.yml`), without anyone starting it. Once a day it looks
at the author's newest release. If that version is not released here yet, it
builds the packages, installs them, checks that the application opens, and
publishes them with `SHA256SUMS` as `v` and the version, such as `v1.33.0`.

If any step fails, nothing is published and the next day tries again. A version
that is already published is never changed.

To check right away: **Actions → Release → Run workflow**, branch `main`.
