##
##  perl-gd.spec -- OpenPKG RPM Specification
##  Copyright (c) 2000-2004 The OpenPKG Project <http://www.openpkg.org/>
##  Copyright (c) 2000-2004 Ralf S. Engelschall <rse@engelschall.com>
##  Copyright (c) 2000-2004 Cable & Wireless <http://www.cw.com/>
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

#   versions of individual parts
%define       V_gd             2.11
%define       V_gdtextutil     0.86
%define       V_gdbarcode      1.14
%define       V_gdgraph        1.43
%define       V_gdgraph3d      0.56
%define       V_gdgraphmap     1.05
%define       V_chart          2.3
%define       V_chartthreed    0.01
%define       V_chartplot      0.11
%define       V_imagetimeline  0.08

#   package information
Name:         perl-gd
Summary:      Perl Modules for use with GD
URL:          http://www.cpan.org/
Vendor:       Perl Community
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        BASE
Group:        Language
License:      GPL/Artistic
Version:      20040203
Release:      20040203

#   list of sources
Source0:      http://www.cpan.org/modules/by-module/GD/GD-%{V_gd}.tar.gz
Source1:      http://www.cpan.org/modules/by-module/GD/GDTextUtil-%{V_gdtextutil}.tar.gz
Source2:      http://www.cpan.org/modules/by-module/GD/GD-Barcode-%{V_gdbarcode}.tar.gz
Source3:      http://www.cpan.org/modules/by-module/GD/GDGraph-%{V_gdgraph}.tar.gz
Source4:      http://www.cpan.org/modules/by-module/GD/GDGraph3d-%{V_gdgraph3d}.tar.gz
Source5:      http://www.cpan.org/modules/by-module/GD/GDGraph-Map-%{V_gdgraphmap}.tgz
Source6:      http://www.cpan.org/modules/by-module/Chart/Chart-%{V_chart}.tar.gz
Source7:      http://www.cpan.org/modules/by-module/Chart/Chart-ThreeD-%{V_chartthreed}.tar.gz
Source8:      http://www.cpan.org/modules/by-module/Chart/Chart-Plot-%{V_chartplot}.tar.gz
Source9:      http://www.cpan.org/modules/by-module/Image/Image-Timeline-%{V_imagetimeline}.tar.gz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, perl, perl-openpkg >= 20040126, gd >= 2.0.7
PreReq:       OpenPKG, openpkg >= 20040130, perl, perl-openpkg >= 20040126, gd >= 2.0.7
AutoReq:      no
AutoReqProv:  no

%description
    Various modules for using the GD library from within the Perl
    language plus additional functionality for drawing various types of
    charts and graphs.
    - GD (%{V_gd})
    - GD::TextUtil (%{V_gdtextutil})
    - GD::Barcode (%{V_gdbarcode})
    - GD::Graph (%{V_gdgraph})
    - GD::Graph::3d (%{V_gdgraph3d})
    - GD::Graph::Map (%{V_gdgraphmap})
    - Chart (%{V_chart})
    - Chart::ThreeD (%{V_chartthreed})
    - Chart::Plot (%{V_chartplot})
    - Image::Timeline (%{V_imagetimeline})

%track
    prog perl-gd:Chart = {
        version   = 2.3
        url       = http://www.cpan.org/modules/by-module/Chart/
        regex     = Chart-(__VER__)\.tar\.gz
    }
    prog perl-gd:Chart-Plot = {
        version   = 0.11
        url       = http://www.cpan.org/modules/by-module/Chart/
        regex     = Chart-Plot-(__VER__)\.tar\.gz
    }
    prog perl-gd:Chart-ThreeD = {
        version   = 0.01
        url       = http://www.cpan.org/modules/by-module/Chart/
        regex     = Chart-ThreeD-(__VER__)\.tar\.gz
    }
    prog perl-gd:GD = {
        version   = 2.11
        url       = http://www.cpan.org/modules/by-module/GD/
        regex     = GD-(__VER__)\.tar\.gz
    }
    prog perl-gd:GD-Barcode = {
        version   = 1.14
        url       = http://www.cpan.org/modules/by-module/GD/
        regex     = GD-Barcode-(__VER__)\.tar\.gz
    }
    prog perl-gd:GDGraph = {
        version   = 1.43
        url       = http://www.cpan.org/modules/by-module/GD/
        regex     = GDGraph-(__VER__)\.tar\.gz
    }
    prog perl-gd:GDGraph-Map = {
        version   = 1.05
        url       = http://www.cpan.org/modules/by-module/GD/
        regex     = GDGraph-Map-(__VER__)\.tgz
    }
    prog perl-gd:GDGraph3d = {
        version   = 0.56
        url       = http://www.cpan.org/modules/by-module/GD/
        regex     = GDGraph3d-(__VER__)\.tar\.gz
    }
    prog perl-gd:GDTextUtil = {
        version   = 0.86
        url       = http://www.cpan.org/modules/by-module/GD/
        regex     = GDTextUtil-(__VER__)\.tar\.gz
    }
    prog perl-gd:Image-Timeline = {
        version   = 0.08
        url       = http://www.cpan.org/modules/by-module/Image/
        regex     = Image-Timeline-(__VER__)\.tar\.gz
    }

%prep
    %setup0 -q -c
    %setup1 -q -T -D -a 1
    %setup2 -q -T -D -a 2
    %setup3 -q -T -D -a 3
    %setup4 -q -T -D -a 4
    %setup5 -q -T -D -a 5
    %setup6 -q -T -D -a 6
    %setup7 -q -T -D -a 7
    %setup8 -q -T -D -a 8
    %setup9 -q -T -D -a 9

%build

%install
    %{l_prefix}/bin/perl-openpkg prepare
    %{l_prefix}/bin/perl-openpkg -d %{SOURCE0}  configure build install
    %{l_prefix}/bin/perl-openpkg -d %{SOURCE1}  configure build install
    %{l_prefix}/bin/perl-openpkg -d %{SOURCE2}  configure build install
    %{l_prefix}/bin/perl-openpkg -d %{SOURCE3}  configure build install
    %{l_prefix}/bin/perl-openpkg -d %{SOURCE4}  configure build install
    %{l_prefix}/bin/perl-openpkg -d %{SOURCE5}  configure build install
    %{l_prefix}/bin/perl-openpkg -d %{SOURCE6}  configure build install
    %{l_prefix}/bin/perl-openpkg -d %{SOURCE7}  configure build install
    %{l_prefix}/bin/perl-openpkg -d %{SOURCE8}  configure build install
    %{l_prefix}/bin/perl-openpkg -d %{SOURCE9}  configure build install
    %{l_prefix}/bin/perl-openpkg -F perl-openpkg-files fixate cleanup
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std} `cat perl-openpkg-files`

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

