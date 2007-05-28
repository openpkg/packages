##
##  uvscan.spec -- OpenPKG RPM Package Specification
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

#   package versions
%define       V_engine      4.32
%define       V_engine_comp 432
%define       V_datfiles    5040

#   package information
Name:         uvscan
Summary:      McAfee VirusScan
URL:          http://www.mcafee.com/
Vendor:       Network Associates
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        AntiVirus
License:      Commercial/Free-Trial
Version:      %{V_engine}.%{V_datfiles}
Release:      20070528

#   list of sources
Source0:      ftp://ftp.mcafee.com/pub/antivirus/datfiles/4.x/dat-%{V_datfiles}.tar
Source1:      http://download.nai.com/products/evaluation/virusscan/english/cmdline/bsd/v%{V_engine}/vbsd%{V_engine_comp}e.tar.Z
Source2:      http://download.nai.com/products/evaluation/virusscan/english/cmdline/linux/v%{V_engine}/intel/vlnx%{V_engine_comp}e.tar.Z
Source3:      http://download.nai.com/products/evaluation/virusscan/english/cmdline/sun/v%{V_engine}/vsun%{V_engine_comp}e.tar.Z
Source4:      uvscan.sh
Source5:      rc.uvscan
%NoSource     0
%NoSource     1
%NoSource     2
%NoSource     3

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20060823
PreReq:       OpenPKG, openpkg >= 20060823, curl, tar
AutoReq:      no
AutoReqProv:  no

%description
    This is the free-trail version of the NAI McAfee VirusScan 4
    command line virus scanner for Unix.

%track
    prog uvscan:datfiles = {
        comment   = "rse: updates occur partly bi-daily, so track only every tenths version"
        version   = %{V_datfiles}
        url       = ftp://ftp.mcafee.com/pub/antivirus/datfiles/4.x/
        regex     = dat-(\d\d\d0).tar
    }

%prep
    %setup -q -c -T

    #   unpack platform-specific Engine
    case "%{l_platform -t}" in
        *-freebsd* ) engine="%{SOURCE1}" ;;
        *-linux*   ) engine="%{SOURCE2}" ;;
        *-sunos*   ) engine="%{SOURCE3}" ;;
        * ) echo "Sorry, platform %{l_platform -t} not supported" 1>&2; exit 1 ;;
    esac
    ( mkdir engine; cd engine
      %{l_gzip} -d -c $engine | %{l_tar} xf -
    ) || exit $?

    #   unpack latest DAT file set
    ( mkdir datfiles; cd datfiles
      %{l_tar} xf %{SOURCE0}
    ) || exit $?

%build

%install
    rm -rf $RPM_BUILD_ROOT

    #   create installation hierarchy
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/uvscan \
        $RPM_BUILD_ROOT%{l_prefix}/var/uvscan/data \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1

    #   install Engine
    ( cd engine
      (echo "n"; echo "n"; echo "n"; echo "n"; echo "n") |\
      ./install-uvscan $RPM_BUILD_ROOT%{l_prefix}/libexec/uvscan/
    ) || exit $?

    #   post-adjust Engine installation
    for dat in clean names scan; do
        rm -f $RPM_BUILD_ROOT%{l_prefix}/libexec/uvscan/$dat.dat
    done
    rm -f $RPM_BUILD_ROOT%{l_prefix}/libexec/uvscan/*.txt
    rm -f $RPM_BUILD_ROOT%{l_prefix}/libexec/uvscan/*.pdf
    rm -f $RPM_BUILD_ROOT%{l_prefix}/libexec/uvscan/uninstall-uvscan
    mv  $RPM_BUILD_ROOT%{l_prefix}/libexec/uvscan/uvscan.1 \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1/uvscan.1

    #   install Engine command line wrapper
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE uvscan.sh} $RPM_BUILD_ROOT%{l_prefix}/bin/uvscan

    #   install initial DAT file set
    %{l_shtool} install -c -m 644 \
        datfiles/*.dat $RPM_BUILD_ROOT%{l_prefix}/var/uvscan/data/
    echo "%{V_datfiles}" >VERSION
    %{l_shtool} install -c -m 644 \
        VERSION $RPM_BUILD_ROOT%{l_prefix}/var/uvscan/data/

    #   install run-command script
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE rc.uvscan} $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d/

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

