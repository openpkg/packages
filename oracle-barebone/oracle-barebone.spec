##
##  oracle-barebone.spec -- OpenPKG RPM Specification
##  Copyright (c) 2000-2003 The OpenPKG Project <http://www.openpkg.org/>
##  Copyright (c) 2000-2003 Ralf S. Engelschall <rse@engelschall.com>
##  Copyright (c) 2000-2003 Cable & Wireless <http://www.cw.com/>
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
Name:         oracle-barebone
Summary:      Oracle Barebone Distribution
URL:          -
Vendor:       The OpenPKG Project
Packager:     The OpenPKG Project
Distribution: OpenPKG [PRIV]
Group:        Database
License:      Commercial
Version:      9.2.0.1
Release:      20031230

#   list of sources
Source0:      http://www.oracle.com/::/oracle-barebone-%{version}.ix86-linux.cpio.bz2
Source1:      http://www.oracle.com/::/oracle-barebone-%{version}.sparc64-solaris.cpio.bz2
Source2:      oracle-barebone.txt
Source3:      oracle-barebone.pl
%NoSource     0
%NoSource     1

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20030908, cpio
PreReq:       OpenPKG, openpkg >= 20030908
AutoReq:      no
AutoReqProv:  no

%description
    This is the Oracle Barebone distribution, containing the Oracle 9i
    9.2.0.1 Client C API. It is a stripped down installation file set of
    a standard Oracle 9i Client Run-Time installation.

%prep
    %setup -D -T -c

%build

%install
    #   create installation area
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/share/oracle-barebone

    #   unpack barebone distribution
    #   (rpmlint workaround: %{SOURCE2} %{SOURCE3})
    ( cd $RPM_BUILD_ROOT%{l_prefix}/share/oracle-barebone
      case "%{l_platform -t}" in
          i?86*-linux*  ) cpio="%{SOURCE0}" ;;
          sun4*-sunos5* ) cpio="%{SOURCE1}" ;;
          * ) echo "Platform \"%{l_platform -t}\" not supported" 1>&2; exit 1 ;;
      esac
      %{l_bzip2} -d -c $cpio | %{l_prefix}/bin/cpio -idmu
    ) || exit $?

    #   fake unix.rgs file (some users like DBD::Oracle use it
    #   to figure out the Oracle version number
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/share/oracle-barebone/install
    echo "rdbms %{version}" \
        >$RPM_BUILD_ROOT%{l_prefix}/share/oracle-barebone/install/unix.rgs

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

