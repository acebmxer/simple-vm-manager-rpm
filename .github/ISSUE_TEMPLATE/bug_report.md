---
name: Bug report
about: Something in the RPM package does not work as documented
title: '[Bug] '
labels: bug
assignees: ''
---

<!-- This repository only makes the package. Problems inside the application
     belong at https://github.com/jpaferreira-git/simple-vm-manager/issues -->

## What happened

<!-- What you did and what you saw. Paste error messages exactly. -->

## What you expected

## Steps to reproduce

1. Install the package with `sudo dnf install ./simple-vm-manager-...rpm`
2. Open Simple VM Manager from the menu
3. See error

## Output

<!-- What dnf or rpmbuild printed, or what `simple-vm-manager` prints when
     started from a terminal, with server addresses, usernames and anything else
     sensitive removed. -->

```
(paste output here)
```

## Environment

| Field | Value |
|-------|-------|
| Package version | <!-- output of `rpm -q simple-vm-manager` --> |
| Installed from | <!-- a release, a GitHub build run (link it), or built yourself --> |
| Distro & version | <!-- e.g. Fedora 45 --> |
| Processor type | <!-- output of `uname -m`, e.g. x86_64 --> |
| Desktop | <!-- e.g. KDE Plasma on Wayland, GNOME on Wayland --> |

## Where does it fail?

- [ ] Building the package
- [ ] Installing, updating or removing it
- [ ] The menu entry or icon
- [ ] Starting the application
- [ ] Not sure

## Additional context

<!-- Screenshots, or anything else that might help. -->
