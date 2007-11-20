##
##  gsview.spec -- OpenPKG RPM Package Specification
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
Name:         gsview
Summary:      Ghostscript Graphical User Interface
URL:          http://www.cs.wisc.edu/~ghost/gsview/
Vendor:       Russell Lang
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Postscript
License:      GPL
Version:      4.9
Release:      20071120

#   list of sources
Source0:      ftp://mirror.cs.wisc.edu/pub/mirrors/ghost/ghostgum/gsview-%{version}.tar.gz
Patch0:       gsview.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, make
PreReq:       OpenPKG, openpkg >= 20040130
BuildPreReq:  X11, gtk
PreReq:       X11, gtk
AutoReq:      no
AutoReqProv:  no

%description
    GSview is a graphical interface for Ghostscript, the interpreter for
    the PostScript page description language. For documents following
    the Adobe PostScript Document Structuring Conventions, GSview allows
    selected pages to be viewed or printed.

%track
    prog gsview = {
        version   = %{version}
        url       = ftp://mirror.cs.wisc.edu/pub/mirrors/ghost/ghostgum/
        regex     = gsview-(__VER__)\.tar\.gz
    }

%prep
    %setup -q
    %patch -p0

%build
    cflags=""
    ldflags=""
    libs=""
    case "%{l_platform -t}" in
        *-freebsd*  ) libs="-lpthread" ;;
        *-linux*    ) libs="-lpthread -lrt" ;;
        *-sunos*    ) cflags="-DMULTITHREAD"; libs="-lpthread -lposix4 -lrt" ;;
    esac
    %{l_make} %{l_mflags} -f srcunx/unx.mak \
        GSVIEW_ROOT="%{l_prefix}" \
        GSVIEW_ETCPATH="%{l_prefix}/etc" \
        GSVIEW_DOCPATH="%{l_prefix}/share/gsview" \
        GSVIEW_DOCDIR="%{l_prefix}/share/gsview" \
        CC="%{l_cc}" \
        CDEBUG="%{l_cflags -O} %{l_cppflags} $cflags" \
        LDEBUG="%{l_ldflags}" \
        XINCLUDE="$cflags -I`%{l_rc} --query x11_incdir`" \
        PLINK="$ldflags $libs -L`%{l_rc} --query x11_libdir`"

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} -f srcunx/unx.mak install \
        GSVIEW_ROOT="$RPM_BUILD_ROOT%{l_prefix}" \
        GSVIEW_ETCPATH="$RPM_BUILD_ROOT%{l_prefix}/etc" \
        GSVIEW_DOCPATH="$RPM_BUILD_ROOT%{l_prefix}/share/gsview" \
        GSVIEW_DOCDIR="$RPM_BUILD_ROOT%{l_prefix}/share/gsview"
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%config %{l_prefix}/etc/gsview/*'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

