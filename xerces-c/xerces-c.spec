##
##  xerces-c.spec -- OpenPKG RPM Specification
##  Copyright (c) 2000-2002 Cable & Wireless Deutschland GmbH
##  Copyright (c) 2000-2002 Ralf S. Engelschall <rse@engelschall.com>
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

#   package options
%ifndef       with_pth
%define       with_pth           no
%endif

%define       V_xerces           2.1.0
%define       Vs_xerces          2_1_0

#   package information
Name:         xerces-c
Summary:      Validating XML parser
URL:          http://xml.apache.org/xerces-c/
Vendor:       Apache Software Foundation
Packager:     The OpenPKG Project
Distribution: OpenPKG [EVAL]
Group:        Web
License:      Apache Software License 1.1
Version:      %{V_xerces}
Release:      20021207

#   list of sources
Source0:      http://xml.apache.org/dist/xerces-c/stable/xerces-c-src%{Vs_xerces}.tar.gz
Patch0:       xerces-c.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, gcc, make, libtool
PreReq:       OpenPKG
%if "%{with_pth}" == "yes"
BuildPreReq:  pth
PreReq:       pth
%endif
AutoReq:      no
AutoReqProv:  no

%description
    Xerces-C++ is a validating XML parser written in a portable subset of C++.

    Options:
    --define 'with_pth         %{with_pth}'

%prep
    %setup -q -n xerces-c-src%{Vs_xerces}
    %patch0 -p0

%build
    rm -rf $RPM_BUILD_ROOT
    ( XERCESCROOT=`pwd` ; \
      export XERCESCROOT ; \
      %{l_shtool} subst \
          -e 's;@l_ar@;%{l_libtool} --mode=link c++ -static -o;' \
          obj/Makefile.in
      cd $XERCESCROOT/src/xercesc ; \
      autoconf ; \
      os="freebsd" ; \
      pt="pthread" ; \
      case "%{l_target}" in \
          *-freebsd*)    os=freebsd ; pt=pthread ;; \
          *-linux*)      os=linux   ; pt=pthread ;; \
          *-solaris*)    os=solaris ; pt=pthread ;; \
          *-irix*)       os=irix    ; pt=sproc   ;; \
          *-hpux-10.*)   os=hp-10   ; pt=none    ;; \
          *-hpux-11.*)   os=hp-11   ; pt=none    ;; \
          *-aix*)        os=aix     ; pt=pthread ;; \
      esac ; \
      CC="%{l_cc}" \
      CFLAGS="%{l_cflags -O}" \
      CXXFLAGS="%{l_cxxflags -O}" \
      LDFLAGS="%{l_ldflags}" \
      ./runConfigure \
          -P%{l_prefix} \
          -p$os \
          -cgcc \
          -xg++ \
          -minmem \
          -nsocket \
          -tnative \
          -r$pt ; \
      %{l_make} %{l_mflags -O} \
    )

%install
    ( XERCESCROOT=`pwd` ; \
      export XERCESCROOT ; \
      cd $XERCESCROOT/src/xercesc ; \
      %{l_make} %{l_mflags} install "PREFIX=$RPM_BUILD_ROOT%{l_prefix}" ; \
    )
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

