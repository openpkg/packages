##
##  synaptic.spec -- OpenPKG RPM Package Specification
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
Name:         synaptic
Summary:      Graphical User Interface for APT/RPM
URL:          http://www.nongnu.org/synaptic/
Vendor:       Alfredo K. Kojima et al.
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Bootstrapping
License:      GPL
Version:      0.57.2
Release:      20061013

#   list of sources
Source0:      http://savannah.nongnu.org/download/synaptic/synaptic-%{version}.tar.gz
Patch0:       synaptic.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040217, X11, gtk, libglade, apt, gcc, make, pkgconfig, perl, perl-xml
PreReq:       OpenPKG, openpkg >= 20040217, X11, gtk, libglade, apt
AutoReq:      no
AutoReqProv:  no

%description
    Synaptic (formerly Raptor) is a Graphical User Interface (GUI)
    for the RPM version of APT.

%track
    prog synaptic = {
        comment   = "thl/0.57.2 requires apt with is broken"
        version   = %{version}
        url       = http://savannah.nongnu.org/files/?group=synaptic
        regex     = synaptic-(__VER__)\.tar\.gz
    }

%prep
    %setup -q
    %patch -p0
    %{l_shtool} subst \
        -e 's;SizeToStr;synaptic_SizeToStr;' \
        */*.cc */*.h
    %{l_shtool} subst \
        -e 's;^\(SUBDIRS *= *.*\) help\(.*\);\1\2;' \
        Makefile.in
    touch help/C/html_timestamp

%build
    libs="`%{l_rpm_config} --ldflags --libs`"
    case "%{l_platform -t}" in
        *-freebsd4* ) libs="$libs -lc_r"     ;;
        *-freebsd5* ) libs="$libs -lpthread" ;;
        *-linux*    ) libs="$libs -lpthread" ;;
        *-sunos*    ) libs="$libs -lpthread" ;;
    esac
    CC="%{l_cc}" \
    CXX="%{l_cxx}" \
    CFLAGS="%{l_cflags -O}" \
    CPPFLAGS="%{l_cppflags}" \
    CXXFLAGS="%{l_cxxflags}" \
    LDFLAGS="%{l_ldflags}" \
    LIBS="$libs" \
    XMLTO=true \
    ./configure \
        --prefix=%{l_prefix}
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    cp help/C/synaptic-C.omf help/C/synaptic-C.omf.out
    %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/etc/X11
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/share/gnome
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/share/omf
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/share/locale
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/share/applications
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

