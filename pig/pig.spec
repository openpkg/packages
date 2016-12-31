##
##  pig.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2017 OpenPKG Foundation e.V. <http://openpkg.net/>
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
Name:         pig
Summary:      Packet Intruder Generator (PIG)
URL:          https://github.com/rafael-santiago/pig
Vendor:       Rafael Santiago
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Networking
License:      GPL
Version:      20150726
Release:      20150726

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/pig/pig-%{version}.tar.xz

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101
PreReq:       OpenPKG, openpkg >= 20160101

%description
    Packet Intruder Generator (PIG) is a Unix packet crafting tool.
    You can use Pig to test your IDS/IPS among other stuffs. Pig brings
    a bunch of well-known attack signatures ready to be used and you
    can expand this collection with more specific things according your
    requirements. Until now it is possible to create IPv4 signatures
    with transport layer based on TCP or UDP.

%track
    prog pig = {
        version   = %{version}
        url       = http://download.openpkg.org/components/versioned/pig/
        regex     = pig-(__VER__)\.tar\.xz
    }

%prep
    %setup -q -n pig

%build
    cd src
    %{l_cc} %{l_cflags -O} %{l_cppflags} %{l_ldflags} -o pig *.c

%install
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/man/cat8
    %{l_shtool} install -c -s -m 755 \
        src/pig $RPM_BUILD_ROOT%{l_prefix}/bin/
    %{l_shtool} install -c -m 644 \
        README.md $RPM_BUILD_ROOT%{l_prefix}/man/cat8/pig.8
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

