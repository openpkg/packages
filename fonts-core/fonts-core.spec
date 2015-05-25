##
##  fonts-core.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2015 OpenPKG Foundation e.V. <http://openpkg.net/>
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
Name:         fonts-core
Summary:      Microsoft Core Fonts for the Web
URL:          http://corefonts.sourceforge.net/
Vendor:       Microsoft
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Graphics
License:      Freely Available
Version:      20020815
Release:      20150525

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/corefonts/corefonts-%{version}.tar.xz
Source1:      fonts-core.conf
Source2:      fonts-core.txt

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20140101, cabextract
PreReq:       OpenPKG, openpkg >= 20140101

%description
    This is Microsoft Core Fonts, a collection of TrueType
    core fonts for the web that was once freely available from
    http://www.microsoft.com/typography/fontpack/. They are now just
    shown under https://www.microsoft.com/typography/fonts/web.aspx

%track
    prog fonts-core = {
        version   = %{version}
        url       = http://downloads.openpkg.org/components/versioned/corefonts/
        regex     = corefonts-(__VER__)\.tar\.xz
    }

%prep
    %setup -q -n corefonts

%build
    cabextract *.exe
    OIFS="$IFS"; IFS="
"
    for map in `cat %{SOURCE fonts-core.txt}`; do
        eval "mv $map"
    done
    IFS="$OIFS"

%install
    #   install fonts
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/share/fonts-core
    %{l_shtool} install -c -m 644 \
        *.ttf $RPM_BUILD_ROOT%{l_prefix}/share/fonts-core/

    #   provide license and manifest information
    %{l_shtool} install -c -m 644 \
        %{SOURCE fonts-core.txt} $RPM_BUILD_ROOT%{l_prefix}/share/fonts-core/MANIFEST.txt
    %{l_shtool} install -c -m 644 \
        EULA.txt $RPM_BUILD_ROOT%{l_prefix}/share/fonts-core/

    #   hook into fontconfig(1)
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/etc/fontconfig/conf.avail \
        $RPM_BUILD_ROOT%{l_prefix}/etc/fontconfig/conf.d
    %{l_shtool} install -c -m 644 %{l_value -s -a} \
        %{SOURCE fonts-core.conf} \
        $RPM_BUILD_ROOT%{l_prefix}/etc/fontconfig/conf.avail/
    ln -s ../conf.avail/fonts-core.conf \
        $RPM_BUILD_ROOT%{l_prefix}/etc/fontconfig/conf.d/99-fonts-core.conf

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

%post
    #   update fontconfig cache
    $RPM_INSTALL_PREFIX/bin/fc-cache -f 2>/dev/null || true
    exit 0

