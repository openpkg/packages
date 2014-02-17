##
##  lv.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2014 OpenPKG Foundation e.V. <http://openpkg.net/>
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

#   package version
%define       V_opkg 4.51
%define       V_dist 451

#   package information
Name:         lv
Summary:      Multilingual File Viewer
URL:          http://www.ff.iij4u.or.jp/~nrt/lv/
Vendor:       Narita Tomio
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Terminal
License:      GPL
Version:      %{V_opkg}
Release:      20140217

#   list of sources
Source0:      http://www.ff.iij4u.or.jp/~nrt/freeware/lv%{V_dist}.tar.gz

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20120101
PreReq:       OpenPKG, openpkg >= 20120101

%description
    lv(1) is a powerful multilingual file viewer. Apparently, lv looks
    like less(1), a representative file viewer on UNIX as you know, so
    UNIX people (and less people on other OSs) don't have to learn a
    burdensome new interface.

%track
    prog lv = {
        version   = %{version}
        url       = http://www.ff.iij4u.or.jp/~nrt/lv/
        regex     = lv(__VER__)\.tar\.gz
    }

%prep
    %setup -q -n lv%{V_dist}

%build
    (   cd build
        CC="%{l_cc}" \
        CFLAGS="%{l_cflags -O}" \
        ../src/configure \
            --prefix=%{l_prefix}
        %{l_make} %{l_mflags -O}
    ) || exit $?

%install
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/lib/lv \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1
    (   cd build
        %{l_make} %{l_mflags} install \
            prefix=$RPM_BUILD_ROOT%{l_prefix}
    ) || exit $?
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

