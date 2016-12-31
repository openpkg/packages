##
##  hashcat.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2017 OpenPKG Foundation e.V. <http://openpkg.net/>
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
Name:         hashcat
Summary:      Password Recovery Utility
URL:          https://github.com/hashcat/hashcat
Vendor:       Jens Steube
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Cryptography
License:      MIT
Version:      2.00
Release:      20151228

#   list of sources
Source0:      https://github.com/hashcat/hashcat/archive/%{version}.tar.gz
Patch0:       hashcat.patch

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, gcc
PreReq:       OpenPKG, openpkg >= 20160101

%description
    Hashcat is an advanced CPU-based password recovery utility,
    supporting seven unique modes of attack for over 100 optimized
    hashing algorithms.

%track
    prog hashcat = {
        version   = %{version}
        url       = https://github.com/hashcat/hashcat/releases
        regex     = (__VER__)\.tar\.gz
    }

%prep
    %setup -q -n hashcat-%{version}
    %patch -p0

%build
    %{l_make} %{l_mflags} \
        CC="%{l_cc} %{l_cflags -O}" \
        PREFIX=%{l_prefix} \
        posix64

%install
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/share/hashcat
    %{l_shtool} install -c -s -m 755 \
        hashcat-cli* $RPM_BUILD_ROOT%{l_prefix}/bin/hashcat
    cp -rp charsets masks rules salts tables \
        $RPM_BUILD_ROOT%{l_prefix}/share/hashcat/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

