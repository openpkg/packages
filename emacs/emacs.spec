##
##  emacs.spec -- OpenPKG RPM Specification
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
Name:         emacs
Summary:      The GNU EMACS Text Editor
URL:          http://www.gnu.org/software/emacs/
Vendor:       Richard Stallmann et al.
Packager:     The OpenPKG Project
Distribution: OpenPKG [BASE]
Group:        Editor
License:      GPL
Version:      21.3
Release:      20030731

#   package options
%option       with_x11       no
%option       with_jpeg      no
%option       with_png       no

#   package option dependencies
%if "%{with_jpeg}" == "yes" || "%{with_png}" == "yes"
%undefine     with_x11
%define       with_x11       yes
%endif

#   list of sources
Source0:      ftp://ftp.gnu.org/gnu/emacs/emacs-%{version}.tar.gz
Patch0:       emacs.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20030708, make, texinfo
PreReq:       OpenPKG, openpkg >= 20030708
%if "%{with_x11}" == "yes"
BuildPreReq:  X11
PreReq:       X11
%if "%{with_jpeg}" == "yes"
BuildPreReq:  jpeg
PreReq:       jpeg
%endif
%if "%{with_png}" == "yes"
BuildPreReq:  png, zlib
PreReq:       png, zlib
%endif
%endif
AutoReq:      no
AutoReqProv:  no

%description
    The popular GNU EMACS text editor.

%prep
    %setup -q
    %patch -p0

%build
    %{l_shtool} subst \
        -e 's;/${version}/;/;g' \
        -e 's;/${version};;g' \
        -e 's;/${configuration};;g' \
        configure
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    ./configure \
        --prefix=%{l_prefix} \
%if "%{with_x11}" == "yes"
        --with-x \
        --x-includes=`%{l_prefix}/etc/rc --query x11_incdir` \
        --x-libraries=`%{l_prefix}/etc/rc --query x11_libdir` \
%if "%{with_jpeg}" == "yes"
        --with-jpeg \
%endif
%if "%{with_png}" == "yes"
        --with-png \
%endif
        --with-x-toolkit=yes
%else
        --with-x-toolkit=no \
        --without-x
%endif
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install \
        prefix=$RPM_BUILD_ROOT%{l_prefix} \
        exec_prefix=$RPM_BUILD_ROOT%{l_prefix}
    rm -f $RPM_BUILD_ROOT%{l_prefix}/info/dir
    rm -f $RPM_BUILD_ROOT%{l_prefix}/bin/emacs-%{version}
    rm -f $RPM_BUILD_ROOT%{l_prefix}/bin/rcs-checkin
    rm -f $RPM_BUILD_ROOT%{l_prefix}/bin/[ce]tags
    rm -f $RPM_BUILD_ROOT%{l_prefix}/man/man1/[ce]tags.1
    rm -f $RPM_BUILD_ROOT%{l_prefix}/bin/b2m
    mv $RPM_BUILD_ROOT%{l_prefix}/info $RPM_BUILD_ROOT%{l_prefix}/info.old
    %{l_shtool} mkdir -f -p -m 755 $RPM_BUILD_ROOT%{l_prefix}/info
    mv $RPM_BUILD_ROOT%{l_prefix}/info.old/emacs* $RPM_BUILD_ROOT%{l_prefix}/info/
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/info.old
    rm -rf \
        $RPM_BUILD_ROOT%{l_prefix}/share/emacs/etc/[A-C]* \
        $RPM_BUILD_ROOT%{l_prefix}/share/emacs/etc/D[A-N]* \
        $RPM_BUILD_ROOT%{l_prefix}/share/emacs/etc/D[P-Z]* \
        $RPM_BUILD_ROOT%{l_prefix}/share/emacs/etc/[E-Z]* \
        $RPM_BUILD_ROOT%{l_prefix}/share/emacs/etc/[a-z]*
    rmdir $RPM_BUILD_ROOT%{l_prefix}/share/emacs/leim
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

