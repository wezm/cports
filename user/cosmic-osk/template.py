pkgname = "cosmic-osk"
pkgver = "1.12.0"
pkgrel = 0
build_style = "cargo"
hostmakedepends = ["cargo-auditable", "pkgconf"]
makedepends = ["rust-std", "libxkbcommon-devel", "udev-devel"]
depends = ["cosmic-icon-theme"]
pkgdesc = "COSMIC on-screen keyboard"
license = "GPL-3.0-only"
url = "https://github.com/pop-os/cosmic-osk"
source = f"{url}/archive/refs/tags/epoch-{pkgver}.tar.gz"
sha256 = "bca637910ecd77ede3a82c48ad6f9447ed17d179626daec6ebeec8d54e13a5e1"
# no tests
options = ["!check"]


def install(self):
    from cbuild.util import cargo

    self.install_bin(cargo.target_path(self, "cosmic-osk"))
