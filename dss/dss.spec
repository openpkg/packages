##
##  dss.spec -- OpenPKG RPM Specification
##  Copyright (c) 2000-2003 Cable & Wireless Deutschland GmbH
##  Copyright (c) 2000-2003 The OpenPKG Project <http://www.openpkg.org/>
##  Copyright (c) 2000-2003 Ralf S. Engelschall <rse@engelschall.com>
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
%define       V_opkg       4.1.3
%define       V_dss        4_1_3

#   package information
Name:         dss
Summary:      Darwin Streaming Server
URL:          http://developer.apple.com/darwin/projects/streaming/
Vendor:       Apple Computer, Incorporated
Packager:     The OpenPKG Project
Distribution: OpenPKG [JUNK]
Group:        Video
License:      APSL
Version:      %{V_opkg}
Release:      20030411

#   list of sources
Source0:      http://www.opensource.apple.com/projects/streaming/source/DSS-%{V_dss}.src.tar.gz
Source1:      rc.dss
%NoSource     0

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20030103, make, gcc, perl
PreReq:       OpenPKG, openpkg >= 20030103, perl
AutoReq:      no
AutoReqProv:  no

%description
    The Darwin Streaming Server is server technology which allows you
    to send streaming QuickTime data to clients across the Internet
    using the industry standard RTP and RTSP protocols. It is based on
    the same code as Apple's QuickTime Streaming Server.

%prep
    %setup -q -n DSS-%{V_dss}.src
    %{l_shtool} subst \
        -e 's;/etc/streaming/;%{l_prefix}/etc/dss/;' \
        -e 's;/etc/\(streamingserver.conf\);%{l_prefix}/etc/dss/\1;' \
        APIModules/QTSSAccessModule/QTSSAccessModule.cpp \
        APIModules/QTSSDemoAuthorizationModule.bproj/QTSSDemoModule.cpp \
        APIModules/QTSSReflectorModule/QTSSRelayModule.cpp \
        MP3Broadcaster/MP3Broadcaster.cpp \
        Server.tproj/main.cpp \
        StreamingProxy.tproj/proxy_unix.c \
        WebAdmin/src/streamingadminserver.pl \
        WebAdmin/streamingadminserver_Darwin.conf

%build
    #   standard opkg build vars
    CC="%{l_cc}" \
    CXX="%{l_cxx}" \
    CFLAGS="%{l_cflags -O}" \
    CXXFLAGS="%{l_cxxflags -O}" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}"

    #   special darwin build vars
    CPLUS=g++
    CCOMP=gcc
    LINKER=g++
    MAKE=make
    INCLUDE_FLAG="-include"

    #   tune according to os
    case "%{l_target}" in
        *-solaris* )
            COMPILER_FLAGS="-D__solaris__ -D_REENTRANT -L/usr/local/lib -R/usr/local/lib"
            CORE_LINK_LIBS="-lpthread -ldl -lsocket -lnsl -lresolv -lm -lcrypt -lstdc++"
            SHARED=-G
            MODULE_LIBS=
            ;;
        *-freebsd* )
            COMPILER_FLAGS=
            CORE_LINK_LIBS="-pthread -lm -lcrypt"
            SHARED=-shared
            MODULE_LIBS="-lgcc -lstdc++"
            ;;
        *-linux*   )
            COMPILER_FLAGS="-D_REENTRANT -D__USE_POSIX -D__linux__ -pipe"
            CORE_LINK_LIBS="-lpthread -ldl -lm -lcrypt -lstdc++"
            SHARED=-shared
            MODULE_LIBS=
            if [ -f /usr/include/socketbits.h ]; then
                NEED_SOCKETBITS=1
                export NEED_SOCKETBITS
            fi
            ;;
        * )
            COMPILER_FLAGS="-D__linux__"
            CORE_LINK_LIBS="-lpthread -ldl -lm -lcrypt"
            SHARED=-shared
            MODULE_LIBS=
            if [ -f /usr/include/socketbits.h ]; then
                NEED_SOCKETBITS=1
                export NEED_SOCKETBITS
            fi
            ;;
    esac

    #   export special darwin vars, set in os conditional logic
    export CPLUS CCOMP LINKER COMPILER_FLAGS INCLUDE_FLAG \
           CORE_LINK_LIBS SHARED MODULE_LIBS

    #   finally build this hog, and its modules too
    (
        cd CommonUtilitiesLib/
        make -f Makefile.POSIX
    )
    (
        cd QTFileLib/
        make -f Makefile.POSIX
    )

    #   the DarwinStreamingServer is built here
    make -f Makefile.POSIX
    (
        cd APIModules/QTSSDemoAuthorizationModule.bproj/
        make -f Makefile.POSIX
    )
    (
        cd APIModules/QTSSRawFileModule.bproj/
        make -f Makefile.POSIX
    )
    (
        cd APIModules/QTSSSpamDefenseModule.bproj/
        make -f Makefile.POSIX
    )
    (
        cd StreamingProxy.tproj/
        make -f Makefile.POSIX
    )
    (
        cd qtpasswd.tproj/
        make -f Makefile.POSIX
    )
    (
        cd PlaylistBroadcaster.tproj/
        make -f Makefile.POSIX
    )
    (
        cd MP3Broadcaster/
        make -f Makefile.POSIX
    )
    (
        cd QTFileTools/QTBroadcaster.tproj/
        make -f Makefile.POSIX
    )
    (
        cd QTFileTools/QTFileInfo.tproj/
        make -f Makefile.POSIX
    )
    (
        cd QTFileTools/QTFileTest.tproj/
        make -f Makefile.POSIX
    )
    (
        cd QTFileTools/QTRTPFileTest.tproj/
        make -f Makefile.POSIX
    )
    (
        cd QTFileTools/QTRTPGen.tproj/
        make -f Makefile.POSIX
    )
    (
        cd QTFileTools/QTSDPGen.tproj/
        make -f Makefile.POSIX
    )
    (
        cd QTFileTools/QTSampleLister.tproj/
        make -f Makefile.POSIX
    )
    (
        cd QTFileTools/QTTrackInfo.tproj/
        make -f Makefile.POSIX
    )

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/etc/dss \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d
    %{l_shtool} install -c -m 755 \
        -e 's;@l_prefix@;%{l_prefix};g' \
        -e 's;@l_susr@;%{l_susr};g' \
        %{SOURCE rc.dss} \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%config %{l_prefix}/etc/dss/*'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

