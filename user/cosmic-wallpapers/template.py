pkgname = "cosmic-wallpapers"
pkgver = "1.12.0"
pkgrel = 0
pkgdesc = "Wallpapers for the COSMIC desktop environment"
license = "GPL-3.0-only"
url = "https://github.com/pop-os/cosmic-wallpapers"
source = f"{url}/archive/refs/tags/epoch-{pkgver}.tar.gz"
sha256 = "3d871f1561ed9e1f2239c770a3aefb1c5399eaf2afcb6a7faf756c2f8cf3ea69"


def install(self):
    prefix = self.chroot_destdir / "usr"
    self.do("make", "install", f"prefix={prefix}")
