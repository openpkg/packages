##
##  cargo-wasi.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2024 OpenPKG Project <http://openpkg.org/>
##
##  Permission to use, copy, modify, and distribute this software for
##  any purpose with or without fee is hereby granted, provided that
##  the above copyright notice and this permission notice appear in all
##  copies.
##
##  THIS SOFTWARE IS PROVIDED ``AS IS'' AND ANY EXPRESSED OR IMPLIED
##  WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF
##  MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED.
##  IN NO EVENT SHALL THE AUTHORS AND COPYRIGHT HOLDERS AND THEIR
##  CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL,
##  SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT
##  LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF
##  USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND
##  ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY,
##  OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT
##  OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF
##  SUCH DAMAGE.
##

#   package information
Name:         cargo-wasi
Summary:      Rust/Cargo Command for WASM/WASI
URL:          https://github.com/bytecodealliance/cargo-wasi
Vendor:       Bytecode Alliance
Packager:     OpenPKG Project
Distribution: OpenPKG Community
Class:        EVAL
Group:        Languages
License:      MIT
Version:      0.1.23
Release:      20210729

#   list of sources
Source0:      https://github.com/bytecodealliance/cargo-wasi/archive/refs/tags/%{version}.tar.gz

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, rust
PreReq:       OpenPKG, openpkg >= 20160101

%description
    The cargo-wasi project is a subcommand for Cargo which provides a
    convenient set of defaults for building and running Rust code on the
    wasm32-wasi target. The "cargo wasi" command makes compiling Rust
    code to WASI buttery-smooth with built-in defaults to avoid needing
    to manage a myriad of tools as part of building a WASM executable.
    WASI is a developing standard and we hope to make it very easy to
    develop Rust code for WASI to both influence the standard as well as
    ensure that Rust code follows WASI best practices. Keep reading for
    more information about how this all works!

%track
    prog cargo-wasi = {
        version   = %{version}
        url       = https://github.com/bytecodealliance/cargo-wasi/releases
        regex     = (\d+\.\d+\.\d+)\.tar\.gz
    }

%prep
    %setup -q -n cargo-wasi-%{version}

%build
    HOME=`pwd`
    cargo build --release

%install
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin
    %{l_shtool} install -c -m 755 \
        target/release/cargo-wasi \
        $RPM_BUILD_ROOT%{l_prefix}/bin/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

