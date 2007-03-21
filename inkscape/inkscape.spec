##
##  inkscape.spec -- OpenPKG RPM Package Specification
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
Name:         inkscape
Summary:      Scalable Vector Graphics Editor
URL:          http://www.inkscape.org/
Vendor:       Bryce Harrington
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        DTP
License:      GPL
Version:      0.45.1
Release:      20070321

#   list of sources
Source0:      http://switch.dl.sourceforge.net/sourceforge/inkscape/inkscape-%{version}.tar.gz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, gcc, perl-xml
PreReq:       OpenPKG, openpkg >= 20040130
BuildPreReq:  glib2, gtk2, gtkmm, xft, gc, libsigcxx, libxslt, popt
PreReq:       glib2, gtk2, gtkmm, xft, gc, libsigcxx, libxslt, popt
AutoReq:      no
AutoReqProv:  no

%description
    Inkscape is an open source SVG editor with capabilities similar to
    Illustrator, CorelDraw, Visio, etcetera. Useful for producing logos,
    technical diagraming, map making, and any other vector artwork,
    Inkscape strives to avoid changing the code within a preexisting SVG
    file. Among many advanced features, it provides user comfort through
    a HIG compliant interface.

    Inkscape's main motivation is to provide the Open Source community
    with a fully XML, SVG, and CSS2 compliant SVG drawing tool.
    Supported SVG features include basic shapes, paths, text, alpha
    blending, transforms, gradients, node editing, SVG to PNG export,
    grouping, and more.

%track
    prog inkscape = {
        version   = %{version}
        url       = http://prdownloads.sourceforge.net/inkscape/
        regex     = inkscape-(\d+(\.\d+)+)\.tar\.gz
    }

%prep
    %setup -q
    %{l_shtool} subst \
        -e 's;^LIBS="-lgc -lpthread -ldl $LIBS";LIBS="-lgc $LIBS";' \
        configure
    %{l_shtool} subst \
        -e 's;ieefp.h;ieeefp.h;g' \
        src/display/bezier-utils.cpp
    case "%{l_platform -t}" in
        *-freebsd* )
            %{l_shtool} subst \
                -e 's;(int)log2(engine.getMultiScanNrColors())+2;4;g' \
                src/trace/potrace/inkscape-potrace.cpp
            ;;
    esac

%build
    CC="%{l_cc}" \
    CXX="%{l_cxx}" \
    CFLAGS="%{l_cflags -O}" \
    CXXFLAGS="%{l_cxxflags -O}" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    ./configure \
        --with-xft \
        --prefix=%{l_prefix}
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install DESTDIR=$RPM_BUILD_ROOT
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/share/locale
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/share/pixmaps
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/share/applications
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

