##
##  xalan-c.spec -- OpenPKG RPM Package Specification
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

#   FIXME: rse: does no longer build under GCC 4.x

#   package version
%define       V_opkg    1.10.0
%define       V_dist    1_10_0

#   package information
Name:         xalan-c
Summary:      XSLT processor
URL:          http://xml.apache.org/xalan-c/
Vendor:       Apache Software Foundation
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        JUNK
Group:        XML
License:      Apache Software License 1.1
Version:      %{V_opkg}
Release:      20070112

#   package options
%option       with_threads  no

#   list of sources
Source0:      http://www.apache.org/dist/xml/xalan-c/Xalan-C_%{V_dist}-src.tar.gz
Patch0:       xalan-c.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 1.2.0, autoconf, gcc >= 3.2.2, make
PreReq:       OpenPKG, openpkg >= 1.2.0
BuildPreReq:  xerces-c >= 2.1.0, xerces-c::with_cpp_namespace = no
PreReq:       xerces-c >= 2.1.0, xerces-c::with_cpp_namespace = no
%if "%{with_threads}" == "yes"
BuildPreReq:  xerces-c::with_threads = yes
PreReq:       xerces-c::with_threads = yes
%else
BuildPreReq:  xerces-c::with_threads = no
PreReq:       xerces-c::with_threads = no
%endif
AutoReq:      no
AutoReqProv:  no

%description
    Xalan is an XSLT processor for transforming XML documents into HTML,
    text, or other XML document types.

%track
    prog xalan-c = {
        disabled
        comment   = "rse: JUNK class package"
        version   = %{V_dist}
        url       = http://www.apache.org/dist/xml/xalan-c/
        regex     = \bXalan-C_(__VER__)-src\.tar\.gz
    }

%prep
    %setup -q -n xml-xalan/c
    %patch -p0

%build
    rm -rf $RPM_BUILD_ROOT
    ( XALANCROOT=`pwd`
      XERCESCROOT=%{l_prefix}
      export XALANCROOT XERCESCROOT
      pf=LINUX
      cf=""
      lf=""
%if "%{with_threads}" == "yes"
      case "%{l_platform -t}" in
          *-freebsd*) pf=freebsd; cf="-pthread"; lf="" ;;
          *-linux*)   pf=linux;   cf="-pthread"; lf="" ;;
          *-hpux*)    pf=hp-11;   cf="-pthread"; lf="" ;;
          *-sunos*)   pf=solaris; cf=""; lf="-lpthread -lsocket -lnsl" ;;
          *-aix*)     pf=aix;     cf="-pthread"; lf="" ;;
      esac
%else
      case "%{l_platform -t}" in
          *-freebsd*) pf=freebsd; cf=""; lf="" ;;
          *-linux*)   pf=linux;   cf=""; lf="" ;;
          *-hpux*)    pf=hp-11;   cf=""; lf="" ;;
          *-sunos*)   pf=solaris; cf=""; lf="-lsocket -lnsl" ;;
          *-aix*)     pf=aix;     cf=""; lf="" ;;
      esac
%endif
      chmod a+x configure
      CFLAGS="%{l_cflags} %{l_cppflags}" \
      CXXFLAGS="%{l_cxxflags} %{l_cppflags}" \
      LDFLAGS="%{l_ldflags} $lf" \
      sh runConfigure \
          -p "$pf" \
          -c "%{l_cc}" \
          -x "%{l_cxx}" \
          -P "%{l_prefix}"
      %{l_make} %{l_mflags}
    ) || exit $?

%install
    %{l_shtool} mkdir -p -m 755 $RPM_BUILD_ROOT%{l_prefix}/bin
    %{l_shtool} install -c -s -m 755 \
        bin/Xalan $RPM_BUILD_ROOT%{l_prefix}/bin/
    %{l_shtool} mkdir -p -m 755 $RPM_BUILD_ROOT%{l_prefix}/lib
    %{l_shtool} install -c -m 644 \
        lib/libxalan-c.a $RPM_BUILD_ROOT%{l_prefix}/lib/
    %{l_shtool} mkdir -p -m 755 $RPM_BUILD_ROOT%{l_prefix}/share/xalan-c
    ( cd c
      for f in `find xdocs -type d \( -name CVS -prune -o -print \)`; do
          %{l_shtool} mkdir -m 755 $RPM_BUILD_ROOT%{l_prefix}/share/xalan-c/$f
      done
      for f in `find xdocs -type d -name CVS -prune -o -type f -print`; do
          %{l_shtool} install -c -m 644 \
              $f $RPM_BUILD_ROOT%{l_prefix}/share/xalan-c/
      done
      cd src
      for f in */*.hpp ; do
          %{l_shtool} mkdir -p -m 755 \
              $RPM_BUILD_ROOT%{l_prefix}/include/xalan/`dirname $f`
          %{l_shtool} install -c -m 644 \
              $f $RPM_BUILD_ROOT%{l_prefix}/include/xalan/
      done
    ) || exit $?
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

