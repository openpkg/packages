
all: openpkg-index.1 openpkg-build.1

openpkg-index.1: openpkg-index.pod
	pod2man --section=1 --quotes=none --release="openpkg-index" --center="OpenPKG Maintenance" openpkg-index.pod >openpkg-index.1

openpkg-build.1: openpkg-build.pod
	pod2man --section=1 --quotes=none --release="openpkg-build" --center="OpenPKG Maintenance" openpkg-build.pod >openpkg-build.1

