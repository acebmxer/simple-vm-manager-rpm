# RPM package of Simple VM Manager by jpaferreira-git, built from an upstream
# release tag. The application is not modified.
#
# Another release: rpmbuild --define "app_version 1.34.0" ...
%{!?app_version:%global app_version 1.33.0}

# cargo's release profile writes no debug information to split out.
%global debug_package %{nil}
# Same as upstream's PKGBUILD: no LTO flags for any C code cargo compiles.
%global _lto_cflags %{nil}

Name:           simple-vm-manager
Version:        %{app_version}
Release:        1%{?dist}
Summary:        Desktop console for XenServer / XCP-ng pools

# MIT: the application. OFL-1.1: the Inter font built into the program.
License:        MIT AND OFL-1.1
URL:            https://github.com/jpaferreira-git/simple-vm-manager
Source0:        %{url}/archive/v%{version}/%{name}-%{version}.tar.gz

ExclusiveArch:  x86_64 aarch64

BuildRequires:  cargo
BuildRequires:  rust
BuildRequires:  gcc
BuildRequires:  desktop-file-utils
BuildRequires:  pkgconf-pkg-config
BuildRequires:  openssl-devel
BuildRequires:  libxkbcommon-devel
BuildRequires:  wayland-devel
BuildRequires:  libX11-devel
BuildRequires:  libXcursor-devel
BuildRequires:  libXrandr-devel
BuildRequires:  libXi-devel
BuildRequires:  mesa-libGL-devel

# Loaded while the program runs, so rpm cannot detect them.
Requires:       libxkbcommon
Requires:       libxkbcommon-x11
Requires:       libwayland-client
Requires:       libwayland-cursor
Requires:       libwayland-egl
Requires:       libX11
Requires:       libX11-xcb
Requires:       libXcursor
Requires:       libXrandr
Requires:       libXi
Requires:       vulkan-loader
Requires:       libglvnd-egl
Requires:       libglvnd-glx
Requires:       mesa-dri-drivers
Requires:       mesa-vulkan-drivers
Requires:       hicolor-icon-theme

%description
A simple desktop console for XenServer and XCP-ng pools: browse servers and
virtual machines, use their consoles, and start, shut down, reboot or suspend
them.

This is a package of jpaferreira-git's Simple VM Manager.

%prep
%autosetup -n %{name}-%{version}

%build
# Downloads the crates pinned in Cargo.lock, so the build needs network access.
cargo build --release --locked

%install
install -Dpm755 target/release/%{name} %{buildroot}%{_bindir}/%{name}
install -Dpm644 packaging/%{name}.desktop %{buildroot}%{_datadir}/applications/%{name}.desktop
install -Dpm644 packaging/%{name}.svg %{buildroot}%{_datadir}/icons/hicolor/scalable/apps/%{name}.svg
# Both licenses are named LICENSE*, so they are installed side by side.
cp -p assets/fonts/LICENSE-Inter.txt .

%check
desktop-file-validate %{buildroot}%{_datadir}/applications/%{name}.desktop

%files
%license LICENSE LICENSE-Inter.txt
%doc README.md
%{_bindir}/%{name}
%{_datadir}/applications/%{name}.desktop
%{_datadir}/icons/hicolor/scalable/apps/%{name}.svg

%changelog
