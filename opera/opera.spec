##
##  opera.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2006 OpenPKG Foundation e.V. <http://openpkg.net/>
##  Copyright (c) 2000-2006 Ralf S. Engelschall <http://engelschall.com/>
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
%define       V_openpkg   8.52
%define       V_bsd_comp  852
%define       V_bsd_real  8.52-20060201.1
%define       V_lnx_comp  852
%define       V_lnx_real  8.52-20060201.1
%define       V_sol_comp  852
%define       V_sol_real  8.52-20060201.1

#   package information
Name:         opera
Summary:      Graphical Web Browser
URL:          http://www.opera.com/
Vendor:       Opera Software
Packager:     OpenPKG
Distribution: OpenPKG
Class:        EVAL
Group:        Web
License:      Commercial
Version:      %{V_openpkg}
Release:      20060219

#   list of sources
Source0:      ftp://ftp.opera.com/pub/opera/unix/freebsd/%{V_bsd_comp}/final/en/static/opera-%{V_bsd_real}-static-qt.i386.freebsd-en.tar.bz2
Source1:      ftp://ftp.opera.com/pub/opera/linux/%{V_lnx_comp}/final/en/i386/static/opera-%{V_lnx_real}-static-qt.i386-en.tar.bz2
Source2:      ftp://ftp.opera.com/pub/opera/unix/solaris/%{V_sol_comp}/final/en/static/opera-%{V_sol_real}-static-qt-sol8-sparc-local-en.tar.bz2
Patch0:       opera.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130
PreReq:       OpenPKG, openpkg >= 20040130, X11
AutoReq:      no
AutoReqProv:  no

%description
    Opera is a the fastest, smallest, most full featured desktop browser
    ever released. Its rendering engine supports W3C's DOM (Document Object
    Model) level 2, nonstandard dynamic HTML (DHTML), CSS1 and CSS2,
    ECMAScript, and has improved HTML 4.01 support, as well as complete
    support for WML 1.3 and 2.0. It is faster, smaller and can dynamically
    change documents through DOM.

%track
    prog opera:freebsd = {
        version   = %{V_bsd_comp}
        url       = ftp://ftp.opera.com/pub/opera/unix/freebsd/
        regex     = (\d\d\d(u\d+)?)[^b]
    }
    prog opera:linux = {
        version   = %{V_lnx_comp}
        url       = ftp://ftp.opera.com/pub/opera/linux/
        regex     = (\d\d\d(u\d+)?)[^b]
    }
    prog opera:solaris = {
        version   = %{V_sol_comp}
        url       = ftp://ftp.opera.com/pub/opera/unix/solaris/
        regex     = (\d\d\d(u\d+)?)[^b]
    }

%prep
    %setup -q -c -T
    case "%{l_platform -t}" in
        i?86-freebsd[456]* ) src="%{SOURCE0}" ;;
        i?86-linux2*       ) src="%{SOURCE1}" ;;
        sun4?-sunos5*      ) src="%{SOURCE2}" ;;
        * ) echo "Platform \"%{l_platform -t}\" not supported" 1>&2; exit 1 ;;
    esac
    %{l_bzip2} -d -c $src | %{l_tar} xf -
    cd opera-*
    %patch -p0

%build

%install
    rm -rf $RPM_BUILD_ROOT
    ( cd opera-*
      ./install.sh \
          --DESTDIR=$RPM_BUILD_ROOT \
          --exec_prefix=%{l_prefix}/libexec/opera \
          --wrapperdir=%{l_prefix}/bin \
          --docdir=%{l_prefix}/doc/opera \
          --sharedir=%{l_prefix}/share/opera \
          --plugindir=%{l_prefix}/libexec/opera \
          --verbose
      rm -rf $RPM_BUILD_ROOT%{l_prefix}/doc >/dev/null 2>&1 || true
    ) || exit $?
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

