##
##  xalan-c.spec -- OpenPKG RPM Specification
##  Copyright (c) 2000-2003 Cable & Wireless Deutschland GmbH
##  Copyright (c) 2000-2003 The OpenPKG Project <http://www.openpkg.org/>
##  Copyright (c) 2000-2003 Ralf S. Engelschall <rse@engelschall.com>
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

%define       V_xalan            1.4
%define       Vs_xalan           1_4

#   package information
Name:         xalan-c
Summary:      XSLT processor
URL:          http://xml.apache.org/xalan-c/
Vendor:       Apache Software Foundation
Packager:     The OpenPKG Project
Distribution: OpenPKG [EVAL]
Group:        Web
License:      Apache Software License 1.1
Version:      %{V_xalan}
Release:      20021206

#   list of sources
Source0:      http://xml.apache.org/dist/xalan-c/Xalan-C_%{Vs_xalan}-src.tar.gz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20021120, autoconf, gcc, make, xerces-c >= 2.1.0
PreReq:       OpenPKG, openpkg >= 20021120, xerces-c >= 2.1.0
AutoReq:      no
AutoReqProv:  no

%description
    Xalan is an XSLT processor for transforming XML documents into HTML,
    text, or other XML document types.

    %options

%prep
    %setup -q -n xml-xalan

%build
    rm -rf $RPM_BUILD_ROOT
    ( XALANCROOT=`pwd` ; \
      XERCESCROOT=%{l_prefix} ; \
      export XALANCROOT XERCESCROOT ; \
      cd c/src ; \
      pf=LINUX; \
      case "%{l_target}" in \
        *-freebsd*)     pf=LINUX ;; \
        *-linux*)       pf=LINUX ;; \
        *-hpux*)        pf=HPUX ;; \
        *-solaris*)     pf=SOLARIS ;; \
        *-aix*)         pf=AIX ;; \
      esac ; \
      CC="%{l_cc}" \
      CFLAGS="%{l_cflags -O}" \
      ./configure \
        --prefix=%{l_prefix} ; \
      %{l_make} %{l_mflags -O} PLATFORM="$pf" \
    )

%install
    ( XALANCROOT=`pwd` ; \
      export XALANCROOT ; \
      cd c/src ; \
      %{l_make} %{l_mflags} install "PREFIX=$RPM_BUILD_ROOT%{l_prefix}"
    )
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

