# simple-vm-manager-rpm

RPM packaging for [Simple VM Manager](https://github.com/jpaferreira-git/simple-vm-manager),
a desktop console for XenServer / XCP-ng pools written by
[jpaferreira-git](https://github.com/jpaferreira-git).

This is not a fork. The application is built from the author's release tags,
unchanged and under its own name. Problems with the application itself belong in
the author's repository; problems with the package belong here.

## Building

On GitHub: **Actions → Build RPM → Run workflow**, then enter a release tag such
as `v1.33.0`. The packages are attached to the run.

To change the version built by default, edit `app_version` at the top of
`simple-vm-manager.spec`.

The build downloads the Rust dependencies listed in the application's
`Cargo.lock`, so it needs network access. On Fedora COPR, turn on
"Enable internet access during builds".

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) and the
[Code of Conduct](CODE_OF_CONDUCT.md). Pull requests target `dev`. Bugs and
ideas go in the [issues](https://github.com/acebmxer/simple-vm-manager-rpm/issues);
to report a security problem, see [SECURITY.md](SECURITY.md).

## Licenses

The packaging files in this repository are under the [MIT license](LICENSE).

The package installs both of the application's own licenses: MIT (`LICENSE`) and
OFL-1.1 for the Inter font (`LICENSE-Inter.txt`).
