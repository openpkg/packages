##
##  libglade.spec -- OpenPKG RPM Specification
##  Copyright (c) 2000-2005 The OpenPKG Project <http://www.openpkg.org/>
##  Copyright (c) 2000-2005 Ralf S. Engelschall <rse@engelschall.com>
##  Copyright (c) 2000-2005 Cable & Wireless <http://www.cw.com/>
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
%define       V_major 2.0
%define       V_minor 1

#   package information
Name:         libglade
Summary:      GLADE Interface File Interface
URL:          http://www.daa.com.au/~james/software/libglade/
Vendor:       James Henstridge
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        EVAL
Group:        Development
License:      LGPL
Version:      %{V_major}.%{V_minor}
Release:      20040207

#   list of sources
Source0:      ftp://ftp.gnome.org/pub/GNOME/sources/libglade/%{V_major}/libglade-%{version}.tar.bz2

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, pkgconfig, gtk2, libxml
PreReq:       OpenPKG, openpkg >= 20040130, pkgconfig, gtk2, libxml
AutoReq:      no
AutoReqProv:  no

%description
    Libglade is a library that performs a similar job to the C source
    output routines in the GLADE user interface builder. Whereas GLADE's
    output routines create C source code that must be compiled, libglade
    builds the interface from an XML file (GLADE's native save format)
    at runtime. This can allow modifying the user interface without
    recompiling.

%track
    prog libglade = {
        version   = %{version}
        url       = ftp://ftp.gnome.org/pub/GNOME/sources/libglade/2.0/
        regex     = libglade-(__VER__)\.tar\.bz2
    }

%prep
    %setup -q

%build
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    ./configure \
        --prefix=%{l_prefix} \
        --disable-shared
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/include/glade \
        $RPM_BUILD_ROOT%{l_prefix}/lib/pkgconfig \
        $RPM_BUILD_ROOT%{l_prefix}/share/libglade
    %{l_shtool} install -c -m 644 \
        glade/*.h $RPM_BUILD_ROOT%{l_prefix}/include/glade/
    %{l_shtool} install -c -m 644 \
        glade/.libs/libglade-%{V_major}.a \
        $RPM_BUILD_ROOT%{l_prefix}/lib/libglade.a
    %{l_shtool} install -c -m 755 \
        glade/.libs/libglade-%{V_major}.la \
        $RPM_BUILD_ROOT%{l_prefix}/lib/libglade.la
    %{l_shtool} install -c -m 644 \
        -e 's;-lglade-2.0;-lglade;' \
        -e 's;libglade-2.0;libglade;' \
        libglade-*.pc $RPM_BUILD_ROOT%{l_prefix}/lib/pkgconfig/
    %{l_shtool} install -c -m 644 \
        glade-*.dtd \
        $RPM_BUILD_ROOT%{l_prefix}/share/libglade/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%not %dir %{l_prefix}/lib/pkgconfig'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

