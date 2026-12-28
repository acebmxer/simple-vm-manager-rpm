# Security policy

## Supported versions

| Version | Supported |
| --- | --- |
| Latest release | :white_check_mark: |
| Older releases | :x: |

Fixes go into the next release rather than being backported. To update, install
the package from the newest
[release](https://github.com/acebmxer/simple-vm-manager-rpm/releases).

## Reporting a vulnerability

Report privately through GitHub, not in a public issue:

1. Open the [Security tab](https://github.com/acebmxer/simple-vm-manager-rpm/security)
   of this repository.
2. Choose **Report a vulnerability**.
3. Describe the issue, how to reproduce it, and what an attacker gains.

Expect an acknowledgement within a few days. Please give a reasonable window
for a fix before disclosing publicly.

## Scope

In scope: the package recipe (`simple-vm-manager.spec`), which covers where the
source comes from, how it is built, and which files the package installs with
which permissions; and the GitHub workflows that build and release the packages.

Out of scope: problems in
[Simple VM Manager](https://github.com/jpaferreira-git/simple-vm-manager) itself
or in the libraries it uses (report those to their projects), and anything
requiring an attacker to already have root on the host.
