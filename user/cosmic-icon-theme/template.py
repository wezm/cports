pkgname = "cosmic-icon-theme"
pkgver = "1.12.0"
pkgrel = 1
hostmakedepends = ["just"]
depends = ["pop-icon-theme"]
pkgdesc = "COSMIC icon theme"
license = "CC-BY-SA-4.0"
url = "https://github.com/pop-os/cosmic-icons"
source = f"{url}/archive/refs/tags/epoch-{pkgver}.tar.gz"
sha256 = "0017b6eecac789496e59f9a4786f2d332ee1f040ba4a71a9116e4be0879f23c4"


def install(self):
    self.do("just", f"rootdir={self.chroot_destdir}", "install")
    self.install_license("LICENSE")
