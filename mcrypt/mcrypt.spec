##
##  mcrypt.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2007 OpenPKG Foundation e.V. <http://openpkg.net/>
##  Copyright (c) 2000-2007 Ralf S. Engelschall <http://engelschall.com/>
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
Name:         mcrypt
Summary:      Cryptography Algorithm Utility
URL:          http://mcrypt.sourceforge.net/
Vendor:       Nikos Mavroyanopoulos
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        PLUS
Group:        Cryptography
License:      GPL
Version:      2.6.6
Release:      20070609

#   list of sources
Source0:      http://switch.dl.sourceforge.net/mcrypt/mcrypt-%{version}.tar.gz
Patch0:       mcrypt.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, gcc, make
PreReq:       OpenPKG, openpkg >= 20040130
BuildPreReq:  libmcrypt >= 2.5.8, mhash >= 0.9.9, zlib
PreReq:       libmcrypt >= 2.5.8, mhash >= 0.9.9, zlib
AutoReq:      no
AutoReqProv:  no

%description
    mcrypt is intended to be a replacement of the old unix crypt(1).
    Unix Crypt(1) was a popular file encryption program on Unix
    boxes. It was based on the Enigma encryption algorithm but it was
    considerable trivialized. Since this was not adequate, even for
    individual privacy needs, I decided to create a similar program
    using some modern block encryption algorithms. Mcrypt also has a
    compatibility mode with Unix crypt(1) and with Solaris des(1).
    It supports all the algorithms and modes found in libmcrypt and
    it is very extendable. At the time writing this, it supports the
    algorithms: BLOWFISH, TWOFISH, DES, TripleDES, 3-WAY, SAFER, LOKI97,
    GOST, RC2, RC6, MARS, IDEA, RIJNDAEL, SERPENT, CAST, ARCFOUR and
    WAKE. Block algorithms are implemented in modes: CFB, CBC, CTR, ECB,
    OFB (8 bit and n bit, where n is the size of the algorithm's block
    length).

%track
    prog mcrypt = {
        version   = %{version}
        url       = http://prdownloads.sourceforge.net/mcrypt/
        regex     = mcrypt-(__VER__)\.tar\.gz
    }

%prep
    %setup -q
    %patch -p0

%build
    CC="%{l_cc} %{l_cppflags}" \
    CFLAGS="%{l_cflags -O} %{l_cppflags}" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    ./configure \
        --prefix=%{l_prefix} \
        --mandir=%{l_prefix}/man \
        --with-libmcrypt-prefix=%{l_prefix} \
        --disable-nls \
        --disable-shared
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install DESTDIR=$RPM_BUILD_ROOT
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

