pkgname = "mercury"
pkgver = "2026.11.28"
pkgrel = 0
build_style = "gnu_configure"
configure_args = [
    "--disable-csharp-grade",
    "--disable-java-grade",
    # "--enable-libgrades=asm_fast.gc,asm_fast.gc.debug.stseg,hlc.gc,hlc.gc.memprof,hlc.gc.prof,hlc.par.gc,asm_fast.gc.profdeep.stseg",
    "--enable-libgrades=none.gc,none.gc.debug,none.gc.debug.stseg,hlc.gc,hlc.gc.memprof,hlc.gc.prof,hlc.par.gc",
]
configure_gen = []
make_dir = "."
hostmakedepends = ["gmake", "pkgconf", "flex", "bison", "perl"]
depends = ["gmake", "perl", "llvm-clang"]
pkgdesc = "Mercury compiler"
license = "GPL-2.0-only"
url = "http://www.mercurylang.org"
source = f"https://github.com/Mercury-Language/mercury-srcdist/archive/rotd-{pkgver.replace('.', '-')}.tar.gz"
sha256 = "47b837d36d8c2f411a24e78c03feaa62794901455670bfbf0def5d3c80eb7a84"
# no check target
options = ["!check", "!lto", "!splitstatic"]
