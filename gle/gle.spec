##
##  gle.spec -- OpenPKG RPM Package Specification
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

#   package information
Name:         gle
Summary:      Graphics Layout Engine (GLE)
URL:          http://www.gle-graphics.org/
Vendor:       Chris Pugmire et al.
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Diagram
License:      BSD
Version:      4.0.12
Release:      20061013

#   package options
%option       with_x11  no
%option       with_qt   no

#   option dependencies
%if "%{with_qt}" == "yes"
%undefine     with_x11
%define       with_x11  yes
%endif

#   list of sources
Source0:      http://switch.dl.sourceforge.net/sourceforge/glx/GLE-%{version}-src.zip
Patch0:       gle.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, infozip, gcc, make
PreReq:       OpenPKG, openpkg >= 20040130
BuildPreReq:  jpeg, png, tiff
PreReq:       jpeg, png, tiff
%if "%{with_x11}" == "yes"
BuildPreReq:  X11
PreReq:       X11
%endif
%if "%{with_qt}" == "yes"
BuildPreReq:  qt4
PreReq:       qt4
%endif
AutoReq:      no
AutoReqProv:  no

%description
    GLE is a graphics language that produces PostScript, EPS, PDF, PNG,
    or JPG ouput from a simple script file. The GLE scripting language
    is full featured with variables, subroutines, logic control,
    looping, and graphing tools. It is great for plotting and charting
    data. GLE can create very complex output with text and graphics
    (including graphs and charts) from a simple plain text file.

%track
    prog gle = {
        version   = %{version}
        url       = http://www.gle-graphics.org/downloads/downloads.html
        regex     = GLE-(__VER__)-src\.zip
    }

%prep
    %setup -q -T -c
    %{l_prefix}/bin/unzip -q -x %{SOURCE0}
    %patch -p0 -d gle4

%build
    cd gle4
%if "%{with_qt}" == "yes"
    export QTDIR=%{l_prefix}
    case "%{l_platform -t}" in
        *-freebsd* ) QMAKESPEC="freebsd-g++"  ;;
        *-linux*   ) QMAKESPEC="linux-g++"    ;;
        *-sunos*   ) QMAKESPEC="solaris-g++"  ;;
        * ) echo "platform %{l_platform -t} not recognized" 2>&1; exit 1 ;;
    esac
    export QMAKESPEC="%{l_prefix}/share/qt/mkspecs/$QMAKESPEC"
%endif
    CC="%{l_cc}" \
    CXX="%{l_cxx}" \
    CFLAGS="%{l_cflags -O}" \
    CXXFLAGS="%{l_cxxflags -O}" \
    CPPFLAGS="%{l_cppflags tiff .}" \
    LDFLAGS="%{l_ldflags}" \
    ./configure \
        --prefix=%{l_prefix} \
%if "%{with_x11}" == "yes"
        --with-x \
%else
        --without-x \
%endif
%if "%{with_qt}" == "yes"
        --with-qt=%{l_prefix} \
%else
        --without-qt \
%endif
        --with-jpeg=%{l_prefix} \
        --with-png=%{l_prefix} \
        --with-tiff=%{l_prefix}
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    ( cd gle4
      %{l_make} %{l_mflags} install DESTDIR=$RPM_BUILD_ROOT
    ) || exit $?
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

