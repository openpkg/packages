##
##  flvtool.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2008 OpenPKG Foundation e.V. <http://openpkg.net/>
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
Name:         flvtool
Summary:      Flash Video Manipulation Tool
URL:          http://www.inlet-media.de/flvtool2
Vendor:       Norman Timmler
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Video
License:      BSD
Version:      1.0.6
Release:      20090307

#   list of sources
Source0:      http://rubyforge.iasi.roedu.net/files/flvtool2/flvtool2-%{version}.tgz
Source1:      flvtool.1

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20060823, ruby18
PreReq:       OpenPKG, openpkg >= 20060823, ruby18
AutoReq:      no
AutoReqProv:  no

%description
    FLVTool2 is a manipulation tool for Adobe Flash Video files (FLV).
    It can calculate a lot of meta data, insert an onMetaData tag, cut
    FLV files, add cue points (onCuePoint), show the FLV structure and
    print meta data information in XML or YAML.

%track
    prog flvtool = {
        version   = %{version}
        url       = http://rubyforge.org/frs/?group_id=1096&release_id=9694
        regex     = flvtool2-(__VER__)\.tgz
    }

%prep
    %setup -q -n flvtool2-%{version}

%build
    ruby18 setup.rb config \
        --prefix=%{l_prefix}

%install
    rm -rf $RPM_BUILD_ROOT
    ruby18 setup.rb install \
        --prefix=$RPM_BUILD_ROOT
    mv  $RPM_BUILD_ROOT%{l_prefix}/bin/flvtool2 \
        $RPM_BUILD_ROOT%{l_prefix}/bin/flvtool
    %{l_shtool} subst \
        -e 's;#! /usr/bin/env ruby;#!%{l_prefix}/bin/ruby18;' \
        $RPM_BUILD_ROOT%{l_prefix}/bin/flvtool
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1
    %{l_shtool} install -c -m 644 \
        %{SOURCE flvtool.1} $RPM_BUILD_ROOT%{l_prefix}/man/man1/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

