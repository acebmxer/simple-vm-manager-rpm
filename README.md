# simple-vm-manager-rpm

RPM packaging for [Simple VM Manager](https://github.com/jpaferreira-git/simple-vm-manager),
a desktop console for XenServer / XCP-ng pools written by
[jpaferreira-git](https://github.com/jpaferreira-git).

This is not a fork. The application is built from the author's release tags,
unchanged and under its own name. Problems with the application itself belong in
the author's repository; problems with the package belong here.

## Installing

A new version of the application is released here automatically, usually within a
day. The packages for Fedora, for x86_64 and aarch64, are under
[Releases](https://github.com/acebmxer/simple-vm-manager-rpm/releases). Download
the file for your Fedora release and processor type, then install it from the
folder it is in, for example:

```bash
sudo dnf install ./simple-vm-manager-1.33.0-1.fc45.x86_64.rpm
```

`SHA256SUMS` in the same release has the checksum of every file.

## Building

On GitHub: **Actions → Build RPM → Run workflow**, then enter a release tag such
as `v1.33.0`. The packages are attached to the run, where GitHub keeps them for a
limited time. How releases are made is in [CONTRIBUTING.md](CONTRIBUTING.md#releases).

To change the version that pushes and pull requests build, edit `app_version` at
the top of `simple-vm-manager.spec`. Releases do not use it.

The build downloads the Rust dependencies listed in the application's
`Cargo.lock`, so it needs network access. On Fedora COPR, turn on
"Enable internet access during builds".

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) and the
[Code of Conduct](CODE_OF_CONDUCT.md). Bugs and ideas go in the
[issues](https://github.com/acebmxer/simple-vm-manager-rpm/issues);
to report a security problem, see [SECURITY.md](SECURITY.md).

## Licenses

The packaging files in this repository are under the [MIT license](LICENSE).

The package installs both of the application's own licenses: MIT (`LICENSE`) and
OFL-1.1 for the Inter font (`LICENSE-Inter.txt`).
