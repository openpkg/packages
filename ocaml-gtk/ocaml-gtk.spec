##
##  ocaml-gtk.spec -- OpenPKG RPM Package Specification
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

#   package version
%define       V_gtk2  2.10.0
%define       V_gtk1  1.2.7

#   package information
Name:         ocaml-gtk
Summary:      Gtk/X11 Interface for OCaml
URL:          http://wwwfun.kurims.kyoto-u.ac.jp/soft/olabl/lablgtk.html
Vendor:       Jacques Garrigue
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        XWindow
License:      LGPL
Version:      %{V_gtk2}
Release:      20071028

#   package options
%option       with_gtk1  yes
%option       with_gtk2  yes

#   list of sources
Source0:      http://wwwfun.kurims.kyoto-u.ac.jp/soft/olabl/dist/lablgtk-%{V_gtk2}.tar.gz
Source1:      http://wwwfun.kurims.kyoto-u.ac.jp/soft/olabl/dist/lablgtk-%{V_gtk1}.tar.gz
Patch0:       ocaml-gtk.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, make, pkgconfig
PreReq:       OpenPKG, openpkg >= 20040130
BuildPreReq:  X11
PreReq:       X11
%if "%{with_gtk1}" == "yes"
BuildPreReq:  gtk
PreReq:       gtk
%endif
%if "%{with_gtk2}" == "yes"
BuildPreReq:  gtk2, librsvg >= 2.13.5, bzip2
PreReq:       gtk2, librsvg >= 2.13.5, bzip2
%endif
AutoReq:      no
AutoReqProv:  no

%description
    This is LablGtk, the Gtk+/X11 bindings for OCaml.

%track
    prog ocaml-gtk = {
        version   = %{version}
        url       = http://wwwfun.kurims.kyoto-u.ac.jp/soft/olabl/lablgtk.html
        regex     = lablgtk-(\d+\.\d+(\.\d+)+)\.tar\.gz
    }

%prep
    %setup -q -c
    %setup -q -T -D -a 1
    %patch -d lablgtk-%{V_gtk2} -p0

%build
%if "%{with_gtk1}" == "yes"
    ( cd lablgtk-%{V_gtk1}
      %{l_make} %{l_mflags} configure \
          CAMLP4O="camlp4 pa_o.cmo pa_op.cmo pr_dump.cmo"
      %{l_make} %{l_mflags}
      %{l_make} %{l_mflags} opt
    ) || exit $?
%endif
%if "%{with_gtk2}" == "yes"
    ( cd lablgtk-%{V_gtk2}
      CC="%{l_cc}" \
      CFLAGS="%{l_cflags -O}" \
      CPPFLAGS="%{l_cppflags}" \
      LDFLAGS="%{l_ldflags}" \
      LIBS="-lbz2" \
      ./configure \
          --prefix=%{l_prefix} \
          --with-rsvg \
          --without-gl \
          --without-glade \
          --without-gnomecanvas \
          --without-gnomeui \
          --without-panel
      %{l_make} %{l_mflags}
      %{l_make} %{l_mflags} opt
    ) || exit $?
%endif

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin
%if "%{with_gtk1}" == "yes"
    ( cd lablgtk-%{V_gtk1}
      %{l_make} %{l_mflags} install \
          LIBDIR=$RPM_BUILD_ROOT%{l_prefix}/lib/ocaml \
          BINDIR=$RPM_BUILD_ROOT%{l_prefix}/bin \
          INSTALLDIR=$RPM_BUILD_ROOT%{l_prefix}/lib/ocaml/lablgtk \
          DLLDIR=$RPM_BUILD_ROOT%{l_prefix}/lib/ocaml/stublibs
    ) || exit $?
%endif
%if "%{with_gtk2}" == "yes"
    ( cd lablgtk-%{V_gtk2}
      %{l_make} %{l_mflags} install DESTDIR=$RPM_BUILD_ROOT
    ) || exit $?
%endif
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

