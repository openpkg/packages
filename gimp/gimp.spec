##
##  gimp.spec -- OpenPKG RPM Specification
##  Copyright (c) 2000-2003 The OpenPKG Project <http://www.openpkg.org/>
##  Copyright (c) 2000-2003 Ralf S. Engelschall <rse@engelschall.com>
##  Copyright (c) 2000-2003 Cable & Wireless <http://www.cw.com/>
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
Name:         gimp
Summary:      GNU Image Manipulation Program
URL:          http://www.gimp.org/
Vendor:       Peter Mattis, Spencer Kimball
Packager:     The OpenPKG Project
Distribution: OpenPKG [PLUS]
Group:        Graphics
License:      GPL
Version:      1.2.5
Release:      20030710

#   list of sources
Source0:      ftp://ftp.gimp.org/pub/gimp/v1.2/v%{version}/gimp-%{version}.tar.bz2
Patch0:       gimp.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20020206, libiconv, gtk, glib
BuildPreReq:  tiff, jpeg, png, zlib, xpm, make
PreReq:       OpenPKG, openpkg >= 20020206, libiconv, gtk, glib
PreReq:       tiff, jpeg, png, zlib, xpm
AutoReq:      no
AutoReqProv:  no

%description
    The GIMP is the GNU Image Manipulation Program. It is a freely
    distributed piece of software suitable for such tasks as photo
    retouching, image composition and image authoring.

%prep
    %setup -q
    %patch -p1

%build
    CC="%{l_cc} %{l_cppflags tiff glib}" \
    CFLAGS="%{l_cflags -O} %{l_cppflags tiff glib}" \
    CPPFLAGS="%{l_cppflags tiff glib}" \
    LDFLAGS="%{l_ldflags}" \
    ./configure \
        --prefix=%{l_prefix} \
        --with-x \
        --x-includes=`%{l_prefix}/etc/rc --query x11_incdir` \
        --x-libraries=`%{l_prefix}/etc/rc --query x11_libdir` \
        --with-gtk-prefix=%{l_prefix} \
        --with-libiconv-prefix=%{l_prefix} \
        --enable-gimpdir=.gimp \
        --with-html-dir=%{l_prefix}/share/gimp/doc \
        --disable-print \
        --disable-perl \
        --disable-nls
    %{l_make} %{l_mflags}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
    rm -f $RPM_BUILD_ROOT%{l_prefix}/info/dir
    rm -f $RPM_BUILD_ROOT%{l_prefix}/lib/lib*.so*
    rm -f $RPM_BUILD_ROOT%{l_prefix}/man/man5/gimprc.5
    mv gimprc-1.2.5 gimprc.5
    for verfile in gimp gimp-remote gimptool; do
        rm -f $RPM_BUILD_ROOT%{l_prefix}/bin/$verfile
        mv  $RPM_BUILD_ROOT%{l_prefix}/bin/$verfile-[0-9].[0-9]* \
            $RPM_BUILD_ROOT%{l_prefix}/bin/$verfile
        rm -f $RPM_BUILD_ROOT%{l_prefix}/man/man1/$verfile.1
        mv  $RPM_BUILD_ROOT%{l_prefix}/man/man1/$verfile-[0-9].[0-9]*.1 \
            $RPM_BUILD_ROOT%{l_prefix}/man/man1/$verfile.1
    done
    %{l_shtool} mkln -f -s \
        $RPM_BUILD_ROOT%{l_prefix}/bin/gimptool \
        $RPM_BUILD_ROOT%{l_prefix}/bin/gimp-config
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

