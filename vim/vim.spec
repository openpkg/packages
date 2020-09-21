##
##  vim.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2020 OpenPKG Project <http://openpkg.org/>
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
%define       V_vl  8.2
%define       V_vs  82
%define       V_pl  1718

#   package information
Name:         vim
Summary:      The Vi (Improved) Text Editor
URL:          http://www.vim.org/
Vendor:       Bram Moolenaar et al.
Packager:     OpenPKG Project
Distribution: OpenPKG Community
Class:        CORE
Group:        Editor
License:      Charityware
Version:      %{V_vl}.%{V_pl}
Release:      20200922

#   package options
%option       with_features   normal
%option       with_multibyte  yes
%option       with_perl       no
%option       with_python     no
%option       with_tcl        no
%option       with_ruby       no
%option       with_terminal   no

#   list of sources
Source0:      ftp://ftp.vim.org/pub/vim/unix/vim-%{V_vl}.tar.bz2
Source2:      rc.vim
Source3:      vimrc
Patch0:       vim.patch
Patch0001:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0001
Patch0002:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0002
Patch0003:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0003
Patch0004:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0004
Patch0005:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0005
Patch0006:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0006
Patch0007:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0007
Patch0008:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0008
Patch0009:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0009
Patch0010:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0010
Patch0011:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0011
Patch0012:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0012
Patch0013:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0013
Patch0014:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0014
Patch0015:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0015
Patch0016:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0016
Patch0017:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0017
Patch0018:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0018
Patch0019:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0019
Patch0020:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0020
Patch0021:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0021
Patch0022:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0022
Patch0023:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0023
Patch0024:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0024
Patch0025:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0025
Patch0026:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0026
Patch0027:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0027
Patch0028:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0028
Patch0029:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0029
Patch0030:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0030
Patch0031:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0031
Patch0032:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0032
Patch0033:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0033
Patch0034:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0034
Patch0035:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0035
Patch0036:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0036
Patch0037:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0037
Patch0038:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0038
Patch0039:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0039
Patch0040:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0040
Patch0041:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0041
Patch0042:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0042
Patch0043:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0043
Patch0044:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0044
Patch0045:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0045
Patch0046:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0046
Patch0047:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0047
Patch0048:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0048
Patch0049:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0049
Patch0050:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0050
Patch0051:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0051
Patch0052:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0052
Patch0053:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0053
Patch0054:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0054
Patch0055:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0055
Patch0056:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0056
Patch0057:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0057
Patch0058:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0058
Patch0059:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0059
Patch0060:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0060
Patch0061:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0061
Patch0062:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0062
Patch0063:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0063
Patch0064:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0064
Patch0065:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0065
Patch0066:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0066
Patch0067:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0067
Patch0068:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0068
Patch0069:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0069
Patch0070:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0070
Patch0071:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0071
Patch0072:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0072
Patch0073:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0073
Patch0074:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0074
Patch0075:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0075
Patch0076:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0076
Patch0077:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0077
Patch0078:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0078
Patch0079:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0079
Patch0080:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0080
Patch0081:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0081
Patch0082:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0082
Patch0083:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0083
Patch0084:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0084
Patch0085:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0085
Patch0086:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0086
Patch0087:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0087
Patch0088:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0088
Patch0089:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0089
Patch0090:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0090
Patch0091:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0091
Patch0092:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0092
Patch0093:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0093
Patch0094:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0094
Patch0095:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0095
Patch0096:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0096
Patch0097:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0097
Patch0098:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0098
Patch0099:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0099
Patch0100:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0100
Patch0101:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0101
Patch0102:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0102
Patch0103:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0103
Patch0104:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0104
Patch0105:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0105
Patch0106:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0106
Patch0107:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0107
Patch0108:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0108
Patch0109:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0109
Patch0110:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0110
Patch0111:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0111
Patch0112:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0112
Patch0113:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0113
Patch0114:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0114
Patch0115:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0115
Patch0116:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0116
Patch0117:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0117
Patch0118:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0118
Patch0119:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0119
Patch0120:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0120
Patch0121:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0121
Patch0122:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0122
Patch0123:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0123
Patch0124:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0124
Patch0125:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0125
Patch0126:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0126
Patch0127:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0127
Patch0128:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0128
Patch0129:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0129
Patch0130:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0130
Patch0131:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0131
Patch0132:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0132
Patch0133:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0133
Patch0134:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0134
Patch0135:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0135
Patch0136:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0136
Patch0137:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0137
Patch0138:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0138
Patch0139:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0139
Patch0140:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0140
Patch0141:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0141
Patch0142:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0142
Patch0143:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0143
Patch0144:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0144
Patch0145:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0145
Patch0146:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0146
Patch0147:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0147
Patch0148:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0148
Patch0149:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0149
Patch0150:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0150
Patch0151:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0151
Patch0152:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0152
Patch0153:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0153
Patch0154:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0154
Patch0155:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0155
Patch0156:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0156
Patch0157:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0157
Patch0158:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0158
Patch0159:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0159
Patch0160:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0160
Patch0161:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0161
Patch0162:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0162
Patch0163:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0163
Patch0164:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0164
Patch0165:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0165
Patch0166:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0166
Patch0167:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0167
Patch0168:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0168
Patch0169:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0169
Patch0170:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0170
Patch0171:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0171
Patch0172:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0172
Patch0173:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0173
Patch0174:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0174
Patch0175:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0175
Patch0176:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0176
Patch0177:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0177
Patch0178:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0178
Patch0179:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0179
Patch0180:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0180
Patch0181:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0181
Patch0182:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0182
Patch0183:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0183
Patch0184:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0184
Patch0185:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0185
Patch0186:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0186
Patch0187:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0187
Patch0188:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0188
Patch0189:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0189
Patch0190:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0190
Patch0191:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0191
Patch0192:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0192
Patch0193:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0193
Patch0194:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0194
Patch0195:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0195
Patch0196:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0196
Patch0197:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0197
Patch0198:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0198
Patch0199:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0199
Patch0200:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0200
Patch0201:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0201
Patch0202:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0202
Patch0203:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0203
Patch0204:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0204
Patch0205:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0205
Patch0206:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0206
Patch0207:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0207
Patch0208:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0208
Patch0209:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0209
Patch0210:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0210
Patch0211:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0211
Patch0212:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0212
Patch0213:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0213
Patch0214:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0214
Patch0215:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0215
Patch0216:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0216
Patch0217:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0217
Patch0218:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0218
Patch0219:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0219
Patch0220:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0220
Patch0221:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0221
Patch0222:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0222
Patch0223:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0223
Patch0224:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0224
Patch0225:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0225
Patch0226:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0226
Patch0227:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0227
Patch0228:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0228
Patch0229:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0229
Patch0230:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0230
Patch0231:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0231
Patch0232:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0232
Patch0233:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0233
Patch0234:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0234
Patch0235:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0235
Patch0236:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0236
Patch0237:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0237
Patch0238:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0238
Patch0239:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0239
Patch0240:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0240
Patch0241:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0241
Patch0242:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0242
Patch0243:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0243
Patch0244:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0244
Patch0245:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0245
Patch0246:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0246
Patch0247:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0247
Patch0248:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0248
Patch0249:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0249
Patch0250:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0250
Patch0251:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0251
Patch0252:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0252
Patch0253:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0253
Patch0254:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0254
Patch0255:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0255
Patch0256:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0256
Patch0257:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0257
Patch0258:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0258
Patch0259:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0259
Patch0260:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0260
Patch0261:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0261
Patch0262:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0262
Patch0263:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0263
Patch0264:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0264
Patch0265:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0265
Patch0266:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0266
Patch0267:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0267
Patch0268:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0268
Patch0269:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0269
Patch0270:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0270
Patch0271:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0271
Patch0272:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0272
Patch0273:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0273
Patch0274:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0274
Patch0275:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0275
Patch0276:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0276
Patch0277:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0277
Patch0278:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0278
Patch0279:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0279
Patch0280:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0280
Patch0281:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0281
Patch0282:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0282
Patch0283:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0283
Patch0284:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0284
Patch0285:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0285
Patch0286:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0286
Patch0287:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0287
Patch0288:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0288
Patch0289:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0289
Patch0290:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0290
Patch0291:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0291
Patch0292:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0292
Patch0293:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0293
Patch0294:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0294
Patch0295:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0295
Patch0296:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0296
Patch0297:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0297
Patch0298:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0298
Patch0299:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0299
Patch0300:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0300
Patch0301:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0301
Patch0302:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0302
Patch0303:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0303
Patch0304:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0304
Patch0305:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0305
Patch0306:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0306
Patch0307:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0307
Patch0308:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0308
Patch0309:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0309
Patch0310:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0310
Patch0311:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0311
Patch0312:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0312
Patch0313:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0313
Patch0314:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0314
Patch0315:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0315
Patch0316:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0316
Patch0317:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0317
Patch0318:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0318
Patch0319:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0319
Patch0320:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0320
Patch0321:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0321
Patch0322:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0322
Patch0323:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0323
Patch0324:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0324
Patch0325:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0325
Patch0326:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0326
Patch0327:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0327
Patch0328:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0328
Patch0329:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0329
Patch0330:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0330
Patch0331:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0331
Patch0332:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0332
Patch0333:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0333
Patch0334:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0334
Patch0335:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0335
Patch0336:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0336
Patch0337:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0337
Patch0338:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0338
Patch0339:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0339
Patch0340:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0340
Patch0341:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0341
Patch0342:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0342
Patch0343:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0343
Patch0344:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0344
Patch0345:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0345
Patch0346:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0346
Patch0347:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0347
Patch0348:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0348
Patch0349:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0349
Patch0350:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0350
Patch0351:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0351
Patch0352:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0352
Patch0353:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0353
Patch0354:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0354
Patch0355:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0355
Patch0356:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0356
Patch0357:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0357
Patch0358:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0358
Patch0359:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0359
Patch0360:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0360
Patch0361:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0361
Patch0362:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0362
Patch0363:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0363
Patch0364:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0364
Patch0365:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0365
Patch0366:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0366
Patch0367:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0367
Patch0368:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0368
Patch0369:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0369
Patch0370:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0370
Patch0371:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0371
Patch0372:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0372
Patch0373:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0373
Patch0374:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0374
Patch0375:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0375
Patch0376:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0376
Patch0377:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0377
Patch0378:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0378
Patch0379:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0379
Patch0380:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0380
Patch0381:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0381
Patch0382:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0382
Patch0383:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0383
Patch0384:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0384
Patch0385:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0385
Patch0386:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0386
Patch0387:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0387
Patch0388:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0388
Patch0389:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0389
Patch0390:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0390
Patch0391:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0391
Patch0392:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0392
Patch0393:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0393
Patch0394:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0394
Patch0395:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0395
Patch0396:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0396
Patch0397:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0397
Patch0398:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0398
Patch0399:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0399
Patch0400:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0400
Patch0401:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0401
Patch0402:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0402
Patch0403:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0403
Patch0404:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0404
Patch0405:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0405
Patch0406:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0406
Patch0407:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0407
Patch0408:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0408
Patch0409:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0409
Patch0410:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0410
Patch0411:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0411
Patch0412:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0412
Patch0413:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0413
Patch0414:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0414
Patch0415:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0415
Patch0416:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0416
Patch0417:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0417
Patch0418:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0418
Patch0419:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0419
Patch0420:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0420
Patch0421:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0421
Patch0422:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0422
Patch0423:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0423
Patch0424:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0424
Patch0425:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0425
Patch0426:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0426
Patch0427:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0427
Patch0428:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0428
Patch0429:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0429
Patch0430:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0430
Patch0431:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0431
Patch0432:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0432
Patch0433:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0433
Patch0434:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0434
Patch0435:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0435
Patch0436:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0436
Patch0437:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0437
Patch0438:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0438
Patch0439:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0439
Patch0440:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0440
Patch0441:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0441
Patch0442:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0442
Patch0443:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0443
Patch0444:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0444
Patch0445:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0445
Patch0446:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0446
Patch0447:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0447
Patch0448:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0448
Patch0449:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0449
Patch0450:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0450
Patch0451:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0451
Patch0452:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0452
Patch0453:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0453
Patch0454:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0454
Patch0455:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0455
Patch0456:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0456
Patch0457:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0457
Patch0458:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0458
Patch0459:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0459
Patch0460:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0460
Patch0461:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0461
Patch0462:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0462
Patch0463:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0463
Patch0464:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0464
Patch0465:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0465
Patch0466:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0466
Patch0467:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0467
Patch0468:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0468
Patch0469:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0469
Patch0470:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0470
Patch0471:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0471
Patch0472:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0472
Patch0473:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0473
Patch0474:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0474
Patch0475:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0475
Patch0476:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0476
Patch0477:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0477
Patch0478:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0478
Patch0479:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0479
Patch0480:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0480
Patch0481:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0481
Patch0482:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0482
Patch0483:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0483
Patch0484:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0484
Patch0485:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0485
Patch0486:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0486
Patch0487:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0487
Patch0488:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0488
Patch0489:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0489
Patch0490:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0490
Patch0491:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0491
Patch0492:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0492
Patch0493:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0493
Patch0494:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0494
Patch0495:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0495
Patch0497:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0497
Patch0498:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0498
Patch0499:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0499
Patch0500:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0500
Patch0501:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0501
Patch0502:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0502
Patch0503:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0503
Patch0504:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0504
Patch0505:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0505
Patch0506:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0506
Patch0507:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0507
Patch0508:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0508
Patch0509:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0509
Patch0510:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0510
Patch0511:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0511
Patch0512:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0512
Patch0513:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0513
Patch0514:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0514
Patch0515:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0515
Patch0516:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0516
Patch0517:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0517
Patch0518:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0518
Patch0519:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0519
Patch0520:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0520
Patch0521:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0521
Patch0522:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0522
Patch0523:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0523
Patch0524:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0524
Patch0525:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0525
Patch0526:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0526
Patch0527:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0527
Patch0528:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0528
Patch0529:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0529
Patch0530:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0530
Patch0531:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0531
Patch0532:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0532
Patch0533:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0533
Patch0534:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0534
Patch0535:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0535
Patch0536:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0536
Patch0537:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0537
Patch0538:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0538
Patch0539:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0539
Patch0540:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0540
Patch0541:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0541
Patch0542:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0542
Patch0543:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0543
Patch0544:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0544
Patch0545:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0545
Patch0546:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0546
Patch0547:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0547
Patch0548:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0548
Patch0549:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0549
Patch0550:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0550
Patch0551:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0551
Patch0552:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0552
Patch0553:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0553
Patch0554:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0554
Patch0555:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0555
Patch0556:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0556
Patch0557:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0557
Patch0558:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0558
Patch0559:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0559
Patch0560:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0560
Patch0561:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0561
Patch0562:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0562
Patch0563:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0563
Patch0564:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0564
Patch0565:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0565
Patch0566:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0566
Patch0567:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0567
Patch0568:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0568
Patch0569:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0569
Patch0570:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0570
Patch0571:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0571
Patch0572:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0572
Patch0573:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0573
Patch0574:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0574
Patch0575:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0575
Patch0576:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0576
Patch0577:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0577
Patch0578:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0578
Patch0579:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0579
Patch0580:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0580
Patch0581:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0581
Patch0582:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0582
Patch0583:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0583
Patch0584:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0584
Patch0585:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0585
Patch0586:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0586
Patch0587:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0587
Patch0588:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0588
Patch0589:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0589
Patch0590:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0590
Patch0591:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0591
Patch0592:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0592
Patch0593:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0593
Patch0594:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0594
Patch0595:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0595
Patch0596:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0596
Patch0597:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0597
Patch0598:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0598
Patch0599:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0599
Patch0600:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0600
Patch0601:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0601
Patch0602:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0602
Patch0603:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0603
Patch0604:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0604
Patch0605:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0605
Patch0606:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0606
Patch0607:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0607
Patch0608:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0608
Patch0609:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0609
Patch0610:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0610
Patch0611:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0611
Patch0612:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0612
Patch0613:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0613
Patch0614:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0614
Patch0615:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0615
Patch0616:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0616
Patch0617:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0617
Patch0618:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0618
Patch0619:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0619
Patch0620:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0620
Patch0621:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0621
Patch0622:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0622
Patch0623:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0623
Patch0624:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0624
Patch0625:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0625
Patch0626:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0626
Patch0627:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0627
Patch0628:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0628
Patch0629:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0629
Patch0630:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0630
Patch0631:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0631
Patch0632:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0632
Patch0633:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0633
Patch0634:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0634
Patch0635:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0635
Patch0636:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0636
Patch0637:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0637
Patch0638:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0638
Patch0639:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0639
Patch0640:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0640
Patch0641:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0641
Patch0642:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0642
Patch0643:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0643
Patch0644:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0644
Patch0645:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0645
Patch0646:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0646
Patch0647:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0647
Patch0648:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0648
Patch0649:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0649
Patch0650:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0650
Patch0651:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0651
Patch0652:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0652
Patch0653:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0653
Patch0654:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0654
Patch0655:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0655
Patch0656:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0656
Patch0657:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0657
Patch0658:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0658
Patch0659:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0659
Patch0660:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0660
Patch0661:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0661
Patch0662:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0662
Patch0663:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0663
Patch0664:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0664
Patch0665:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0665
Patch0666:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0666
Patch0667:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0667
Patch0668:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0668
Patch0669:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0669
Patch0670:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0670
Patch0671:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0671
Patch0672:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0672
Patch0673:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0673
Patch0674:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0674
Patch0675:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0675
Patch0676:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0676
Patch0677:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0677
Patch0678:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0678
Patch0679:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0679
Patch0680:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0680
Patch0681:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0681
Patch0682:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0682
Patch0683:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0683
Patch0684:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0684
Patch0685:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0685
Patch0686:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0686
Patch0687:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0687
Patch0688:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0688
Patch0689:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0689
Patch0690:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0690
Patch0691:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0691
Patch0692:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0692
Patch0693:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0693
Patch0694:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0694
Patch0695:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0695
Patch0696:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0696
Patch0697:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0697
Patch0698:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0698
Patch0699:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0699
Patch0700:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0700
Patch0701:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0701
Patch0702:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0702
Patch0703:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0703
Patch0704:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0704
Patch0705:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0705
Patch0706:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0706
Patch0707:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0707
Patch0708:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0708
Patch0709:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0709
Patch0710:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0710
Patch0711:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0711
Patch0712:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0712
Patch0713:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0713
Patch0714:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0714
Patch0715:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0715
Patch0716:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0716
Patch0717:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0717
Patch0718:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0718
Patch0719:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0719
Patch0720:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0720
Patch0721:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0721
Patch0722:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0722
Patch0723:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0723
Patch0724:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0724
Patch0725:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0725
Patch0726:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0726
Patch0727:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0727
Patch0728:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0728
Patch0729:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0729
Patch0730:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0730
Patch0731:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0731
Patch0732:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0732
Patch0733:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0733
Patch0734:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0734
Patch0735:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0735
Patch0736:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0736
Patch0737:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0737
Patch0738:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0738
Patch0739:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0739
Patch0740:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0740
Patch0741:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0741
Patch0742:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0742
Patch0743:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0743
Patch0744:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0744
Patch0745:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0745
Patch0746:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0746
Patch0747:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0747
Patch0748:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0748
Patch0749:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0749
Patch0750:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0750
Patch0751:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0751
Patch0752:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0752
Patch0753:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0753
Patch0754:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0754
Patch0755:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0755
Patch0756:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0756
Patch0757:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0757
Patch0758:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0758
Patch0759:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0759
Patch0760:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0760
Patch0761:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0761
Patch0762:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0762
Patch0763:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0763
Patch0764:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0764
Patch0765:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0765
Patch0766:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0766
Patch0767:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0767
Patch0768:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0768
Patch0769:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0769
Patch0770:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0770
Patch0771:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0771
Patch0772:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0772
Patch0773:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0773
Patch0774:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0774
Patch0775:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0775
Patch0776:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0776
Patch0777:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0777
Patch0778:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0778
Patch0779:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0779
Patch0780:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0780
Patch0781:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0781
Patch0782:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0782
Patch0783:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0783
Patch0784:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0784
Patch0785:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0785
Patch0786:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0786
Patch0787:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0787
Patch0788:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0788
Patch0789:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0789
Patch0790:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0790
Patch0791:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0791
Patch0792:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0792
Patch0793:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0793
Patch0794:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0794
Patch0795:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0795
Patch0796:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0796
Patch0797:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0797
Patch0798:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0798
Patch0799:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0799
Patch0800:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0800
Patch0801:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0801
Patch0802:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0802
Patch0803:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0803
Patch0804:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0804
Patch0805:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0805
Patch0806:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0806
Patch0807:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0807
Patch0808:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0808
Patch0809:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0809
Patch0810:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0810
Patch0811:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0811
Patch0812:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0812
Patch0813:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0813
Patch0814:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0814
Patch0815:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0815
Patch0816:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0816
Patch0817:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0817
Patch0818:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0818
Patch0819:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0819
Patch0820:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0820
Patch0821:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0821
Patch0822:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0822
Patch0823:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0823
Patch0824:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0824
Patch0825:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0825
Patch0826:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0826
Patch0827:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0827
Patch0828:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0828
Patch0829:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0829
Patch0830:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0830
Patch0831:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0831
Patch0832:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0832
Patch0833:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0833
Patch0834:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0834
Patch0835:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0835
Patch0836:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0836
Patch0837:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0837
Patch0838:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0838
Patch0839:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0839
Patch0840:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0840
Patch0841:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0841
Patch0842:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0842
Patch0843:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0843
Patch0844:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0844
Patch0845:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0845
Patch0846:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0846
Patch0847:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0847
Patch0848:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0848
Patch0849:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0849
Patch0850:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0850
Patch0851:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0851
Patch0852:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0852
Patch0853:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0853
Patch0854:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0854
Patch0855:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0855
Patch0856:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0856
Patch0857:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0857
Patch0858:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0858
Patch0859:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0859
Patch0860:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0860
Patch0861:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0861
Patch0862:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0862
Patch0863:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0863
Patch0864:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0864
Patch0865:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0865
Patch0866:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0866
Patch0867:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0867
Patch0868:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0868
Patch0869:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0869
Patch0870:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0870
Patch0871:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0871
Patch0872:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0872
Patch0873:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0873
Patch0874:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0874
Patch0875:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0875
Patch0876:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0876
Patch0877:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0877
Patch0878:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0878
Patch0879:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0879
Patch0880:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0880
Patch0881:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0881
Patch0882:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0882
Patch0883:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0883
Patch0884:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0884
Patch0885:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0885
Patch0886:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0886
Patch0887:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0887
Patch0888:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0888
Patch0889:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0889
Patch0890:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0890
Patch0891:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0891
Patch0892:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0892
Patch0893:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0893
Patch0894:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0894
Patch0895:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0895
Patch0896:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0896
Patch0897:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0897
Patch0898:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0898
Patch0899:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0899
Patch0900:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0900
Patch0901:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0901
Patch0902:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0902
Patch0903:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0903
Patch0904:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0904
Patch0905:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0905
Patch0906:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0906
Patch0907:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0907
Patch0908:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0908
Patch0909:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0909
Patch0910:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0910
Patch0911:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0911
Patch0912:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0912
Patch0913:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0913
Patch0914:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0914
Patch0915:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0915
Patch0916:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0916
Patch0917:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0917
Patch0918:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0918
Patch0919:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0919
Patch0920:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0920
Patch0921:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0921
Patch0922:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0922
Patch0923:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0923
Patch0924:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0924
Patch0925:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0925
Patch0926:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0926
Patch0927:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0927
Patch0928:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0928
Patch0929:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0929
Patch0930:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0930
Patch0931:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0931
Patch0932:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0932
Patch0933:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0933
Patch0934:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0934
Patch0935:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0935
Patch0936:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0936
Patch0937:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0937
Patch0938:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0938
Patch0939:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0939
Patch0940:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0940
Patch0941:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0941
Patch0942:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0942
Patch0943:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0943
Patch0944:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0944
Patch0945:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0945
Patch0946:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0946
Patch0947:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0947
Patch0948:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0948
Patch0949:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0949
Patch0950:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0950
Patch0951:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0951
Patch0952:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0952
Patch0953:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0953
Patch0954:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0954
Patch0955:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0955
Patch0956:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0956
Patch0957:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0957
Patch0958:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0958
Patch0959:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0959
Patch0960:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0960
Patch0961:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0961
Patch0962:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0962
Patch0963:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0963
Patch0964:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0964
Patch0965:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0965
Patch0966:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0966
Patch0967:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0967
Patch0968:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0968
Patch0969:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0969
Patch0970:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0970
Patch0971:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0971
Patch0972:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0972
Patch0973:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0973
Patch0974:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0974
Patch0975:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0975
Patch0976:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0976
Patch0977:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0977
Patch0978:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0978
Patch0979:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0979
Patch0980:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0980
Patch0981:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0981
Patch0982:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0982
Patch0983:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0983
Patch0984:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0984
Patch0985:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0985
Patch0986:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0986
Patch0987:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0987
Patch0988:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0988
Patch0989:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0989
Patch0990:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0990
Patch0991:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0991
Patch0992:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0992
Patch0993:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0993
Patch0994:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0994
Patch0995:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0995
Patch0996:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0996
Patch0997:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0997
Patch0998:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0998
Patch0999:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.0999
Patch1000:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1000
Patch1001:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1001
Patch1002:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1002
Patch1003:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1003
Patch1004:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1004
Patch1005:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1005
Patch1006:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1006
Patch1007:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1007
Patch1008:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1008
Patch1009:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1009
Patch1010:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1010
Patch1011:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1011
Patch1012:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1012
Patch1013:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1013
Patch1014:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1014
Patch1015:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1015
Patch1016:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1016
Patch1017:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1017
Patch1018:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1018
Patch1019:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1019
Patch1020:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1020
Patch1021:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1021
Patch1022:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1022
Patch1023:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1023
Patch1024:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1024
Patch1025:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1025
Patch1026:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1026
Patch1027:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1027
Patch1028:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1028
Patch1029:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1029
Patch1030:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1030
Patch1031:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1031
Patch1032:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1032
Patch1033:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1033
Patch1034:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1034
Patch1035:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1035
Patch1036:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1036
Patch1037:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1037
Patch1038:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1038
Patch1039:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1039
Patch1040:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1040
Patch1041:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1041
Patch1042:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1042
Patch1043:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1043
Patch1044:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1044
Patch1045:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1045
Patch1046:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1046
Patch1047:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1047
Patch1048:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1048
Patch1049:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1049
Patch1050:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1050
Patch1051:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1051
Patch1052:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1052
Patch1053:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1053
Patch1054:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1054
Patch1055:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1055
Patch1056:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1056
Patch1057:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1057
Patch1058:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1058
Patch1059:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1059
Patch1060:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1060
Patch1061:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1061
Patch1062:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1062
Patch1063:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1063
Patch1064:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1064
Patch1065:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1065
Patch1066:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1066
Patch1067:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1067
Patch1068:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1068
Patch1069:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1069
Patch1070:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1070
Patch1071:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1071
Patch1072:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1072
Patch1073:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1073
Patch1074:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1074
Patch1075:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1075
Patch1076:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1076
Patch1077:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1077
Patch1078:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1078
Patch1079:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1079
Patch1080:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1080
Patch1081:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1081
Patch1082:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1082
Patch1083:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1083
Patch1084:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1084
Patch1085:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1085
Patch1086:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1086
Patch1087:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1087
Patch1088:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1088
Patch1089:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1089
Patch1090:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1090
Patch1091:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1091
Patch1092:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1092
Patch1093:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1093
Patch1094:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1094
Patch1095:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1095
Patch1096:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1096
Patch1097:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1097
Patch1098:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1098
Patch1099:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1099
Patch1100:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1100
Patch1101:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1101
Patch1102:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1102
Patch1103:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1103
Patch1104:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1104
Patch1105:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1105
Patch1106:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1106
Patch1107:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1107
Patch1108:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1108
Patch1109:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1109
Patch1110:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1110
Patch1111:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1111
Patch1112:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1112
Patch1113:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1113
Patch1114:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1114
Patch1115:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1115
Patch1116:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1116
Patch1117:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1117
Patch1118:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1118
Patch1119:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1119
Patch1120:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1120
Patch1121:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1121
Patch1122:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1122
Patch1123:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1123
Patch1124:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1124
Patch1125:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1125
Patch1126:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1126
Patch1127:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1127
Patch1128:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1128
Patch1129:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1129
Patch1130:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1130
Patch1131:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1131
Patch1132:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1132
Patch1133:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1133
Patch1134:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1134
Patch1135:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1135
Patch1136:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1136
Patch1137:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1137
Patch1138:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1138
Patch1139:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1139
Patch1140:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1140
Patch1141:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1141
Patch1142:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1142
Patch1143:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1143
Patch1144:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1144
Patch1145:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1145
Patch1146:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1146
Patch1147:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1147
Patch1148:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1148
Patch1149:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1149
Patch1150:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1150
Patch1151:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1151
Patch1152:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1152
Patch1153:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1153
Patch1154:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1154
Patch1155:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1155
Patch1156:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1156
Patch1157:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1157
Patch1158:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1158
Patch1159:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1159
Patch1160:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1160
Patch1161:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1161
Patch1162:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1162
Patch1163:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1163
Patch1164:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1164
Patch1165:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1165
Patch1166:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1166
Patch1167:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1167
Patch1168:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1168
Patch1169:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1169
Patch1170:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1170
Patch1171:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1171
Patch1172:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1172
Patch1173:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1173
Patch1174:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1174
Patch1175:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1175
Patch1176:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1176
Patch1177:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1177
Patch1178:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1178
Patch1179:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1179
Patch1180:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1180
Patch1181:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1181
Patch1182:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1182
Patch1183:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1183
Patch1184:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1184
Patch1185:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1185
Patch1186:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1186
Patch1187:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1187
Patch1188:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1188
Patch1189:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1189
Patch1190:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1190
Patch1191:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1191
Patch1192:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1192
Patch1193:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1193
Patch1194:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1194
Patch1195:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1195
Patch1196:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1196
Patch1197:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1197
Patch1198:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1198
Patch1199:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1199
Patch1200:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1200
Patch1201:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1201
Patch1202:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1202
Patch1203:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1203
Patch1204:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1204
Patch1205:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1205
Patch1206:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1206
Patch1207:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1207
Patch1208:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1208
Patch1209:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1209
Patch1210:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1210
Patch1211:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1211
Patch1212:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1212
Patch1213:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1213
Patch1214:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1214
Patch1215:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1215
Patch1216:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1216
Patch1217:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1217
Patch1218:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1218
Patch1219:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1219
Patch1220:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1220
Patch1221:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1221
Patch1222:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1222
Patch1223:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1223
Patch1224:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1224
Patch1225:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1225
Patch1226:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1226
Patch1227:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1227
Patch1228:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1228
Patch1229:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1229
Patch1230:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1230
Patch1231:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1231
Patch1232:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1232
Patch1233:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1233
Patch1234:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1234
Patch1235:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1235
Patch1236:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1236
Patch1237:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1237
Patch1238:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1238
Patch1239:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1239
Patch1240:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1240
Patch1241:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1241
Patch1242:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1242
Patch1243:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1243
Patch1244:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1244
Patch1245:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1245
Patch1246:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1246
Patch1247:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1247
Patch1248:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1248
Patch1249:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1249
Patch1250:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1250
Patch1251:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1251
Patch1252:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1252
Patch1253:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1253
Patch1254:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1254
Patch1255:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1255
Patch1256:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1256
Patch1257:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1257
Patch1258:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1258
Patch1259:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1259
Patch1260:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1260
Patch1261:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1261
Patch1262:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1262
Patch1263:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1263
Patch1264:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1264
Patch1265:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1265
Patch1266:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1266
Patch1267:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1267
Patch1268:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1268
Patch1269:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1269
Patch1270:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1270
Patch1271:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1271
Patch1272:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1272
Patch1273:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1273
Patch1274:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1274
Patch1275:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1275
Patch1276:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1276
Patch1277:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1277
Patch1278:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1278
Patch1279:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1279
Patch1280:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1280
Patch1281:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1281
Patch1282:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1282
Patch1283:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1283
Patch1284:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1284
Patch1285:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1285
Patch1286:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1286
Patch1287:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1287
Patch1288:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1288
Patch1289:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1289
Patch1290:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1290
Patch1291:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1291
Patch1292:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1292
Patch1293:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1293
Patch1294:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1294
Patch1295:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1295
Patch1296:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1296
Patch1297:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1297
Patch1298:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1298
Patch1299:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1299
Patch1300:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1300
Patch1301:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1301
Patch1302:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1302
Patch1303:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1303
Patch1304:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1304
Patch1305:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1305
Patch1306:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1306
Patch1307:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1307
Patch1308:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1308
Patch1309:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1309
Patch1310:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1310
Patch1311:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1311
Patch1312:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1312
Patch1313:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1313
Patch1314:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1314
Patch1315:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1315
Patch1316:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1316
Patch1317:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1317
Patch1318:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1318
Patch1319:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1319
Patch1320:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1320
Patch1321:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1321
Patch1322:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1322
Patch1323:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1323
Patch1324:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1324
Patch1325:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1325
Patch1326:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1326
Patch1327:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1327
Patch1328:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1328
Patch1329:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1329
Patch1330:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1330
Patch1331:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1331
Patch1332:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1332
Patch1333:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1333
Patch1334:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1334
Patch1335:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1335
Patch1336:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1336
Patch1337:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1337
Patch1338:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1338
Patch1339:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1339
Patch1340:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1340
Patch1341:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1341
Patch1342:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1342
Patch1343:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1343
Patch1344:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1344
Patch1345:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1345
Patch1346:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1346
Patch1347:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1347
Patch1348:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1348
Patch1349:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1349
Patch1350:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1350
Patch1351:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1351
Patch1352:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1352
Patch1353:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1353
Patch1354:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1354
Patch1355:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1355
Patch1356:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1356
Patch1357:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1357
Patch1358:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1358
Patch1359:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1359
Patch1360:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1360
Patch1361:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1361
Patch1362:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1362
Patch1363:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1363
Patch1364:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1364
Patch1365:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1365
Patch1366:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1366
Patch1367:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1367
Patch1368:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1368
Patch1369:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1369
Patch1370:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1370
Patch1371:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1371
Patch1372:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1372
Patch1373:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1373
Patch1374:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1374
Patch1375:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1375
Patch1376:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1376
Patch1377:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1377
Patch1378:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1378
Patch1379:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1379
Patch1380:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1380
Patch1381:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1381
Patch1382:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1382
Patch1383:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1383
Patch1384:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1384
Patch1385:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1385
Patch1386:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1386
Patch1387:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1387
Patch1388:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1388
Patch1389:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1389
Patch1390:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1390
Patch1391:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1391
Patch1392:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1392
Patch1393:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1393
Patch1394:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1394
Patch1395:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1395
Patch1396:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1396
Patch1397:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1397
Patch1398:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1398
Patch1399:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1399
Patch1400:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1400
Patch1401:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1401
Patch1402:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1402
Patch1403:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1403
Patch1404:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1404
Patch1405:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1405
Patch1406:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1406
Patch1407:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1407
Patch1408:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1408
Patch1409:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1409
Patch1410:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1410
Patch1411:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1411
Patch1412:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1412
Patch1413:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1413
Patch1414:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1414
Patch1415:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1415
Patch1416:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1416
Patch1417:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1417
Patch1418:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1418
Patch1419:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1419
Patch1420:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1420
Patch1421:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1421
Patch1422:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1422
Patch1423:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1423
Patch1424:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1424
Patch1425:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1425
Patch1426:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1426
Patch1427:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1427
Patch1428:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1428
Patch1429:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1429
Patch1430:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1430
Patch1431:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1431
Patch1432:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1432
Patch1433:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1433
Patch1434:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1434
Patch1435:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1435
Patch1436:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1436
Patch1437:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1437
Patch1438:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1438
Patch1439:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1439
Patch1440:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1440
Patch1441:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1441
Patch1442:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1442
Patch1443:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1443
Patch1444:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1444
Patch1445:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1445
Patch1446:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1446
Patch1447:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1447
Patch1448:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1448
Patch1449:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1449
Patch1450:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1450
Patch1451:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1451
Patch1452:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1452
Patch1453:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1453
Patch1454:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1454
Patch1455:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1455
Patch1456:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1456
Patch1457:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1457
Patch1458:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1458
Patch1459:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1459
Patch1460:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1460
Patch1461:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1461
Patch1462:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1462
Patch1463:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1463
Patch1464:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1464
Patch1465:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1465
Patch1466:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1466
Patch1467:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1467
Patch1468:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1468
Patch1469:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1469
Patch1470:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1470
Patch1471:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1471
Patch1472:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1472
Patch1473:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1473
Patch1474:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1474
Patch1475:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1475
Patch1476:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1476
Patch1477:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1477
Patch1478:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1478
Patch1479:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1479
Patch1480:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1480
Patch1481:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1481
Patch1482:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1482
Patch1483:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1483
Patch1484:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1484
Patch1485:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1485
Patch1486:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1486
Patch1487:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1487
Patch1488:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1488
Patch1489:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1489
Patch1490:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1490
Patch1491:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1491
Patch1492:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1492
Patch1493:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1493
Patch1494:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1494
Patch1495:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1495
Patch1496:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1496
Patch1497:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1497
Patch1498:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1498
Patch1499:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1499
Patch1500:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1500
Patch1501:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1501
Patch1502:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1502
Patch1503:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1503
Patch1504:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1504
Patch1505:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1505
Patch1506:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1506
Patch1507:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1507
Patch1508:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1508
Patch1509:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1509
Patch1510:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1510
Patch1511:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1511
Patch1512:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1512
Patch1513:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1513
Patch1514:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1514
Patch1515:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1515
Patch1516:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1516
Patch1517:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1517
Patch1518:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1518
Patch1519:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1519
Patch1520:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1520
Patch1521:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1521
Patch1522:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1522
Patch1523:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1523
Patch1524:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1524
Patch1525:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1525
Patch1526:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1526
Patch1527:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1527
Patch1528:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1528
Patch1529:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1529
Patch1530:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1530
Patch1531:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1531
Patch1532:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1532
Patch1533:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1533
Patch1534:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1534
Patch1535:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1535
Patch1536:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1536
Patch1537:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1537
Patch1538:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1538
Patch1539:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1539
Patch1540:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1540
Patch1541:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1541
Patch1542:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1542
Patch1543:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1543
Patch1544:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1544
Patch1545:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1545
Patch1546:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1546
Patch1547:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1547
Patch1548:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1548
Patch1549:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1549
Patch1550:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1550
Patch1551:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1551
Patch1552:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1552
Patch1553:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1553
Patch1554:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1554
Patch1555:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1555
Patch1556:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1556
Patch1557:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1557
Patch1558:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1558
Patch1559:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1559
Patch1560:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1560
Patch1561:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1561
Patch1562:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1562
Patch1563:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1563
Patch1564:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1564
Patch1565:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1565
Patch1566:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1566
Patch1567:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1567
Patch1568:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1568
Patch1569:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1569
Patch1570:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1570
Patch1571:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1571
Patch1572:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1572
Patch1573:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1573
Patch1574:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1574
Patch1575:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1575
Patch1576:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1576
Patch1577:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1577
Patch1578:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1578
Patch1579:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1579
Patch1580:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1580
Patch1581:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1581
Patch1582:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1582
Patch1583:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1583
Patch1584:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1584
Patch1585:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1585
Patch1586:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1586
Patch1587:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1587
Patch1588:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1588
Patch1589:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1589
Patch1590:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1590
Patch1591:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1591
Patch1592:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1592
Patch1593:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1593
Patch1594:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1594
Patch1595:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1595
Patch1596:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1596
Patch1597:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1597
Patch1598:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1598
Patch1599:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1599
Patch1600:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1600
Patch1601:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1601
Patch1602:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1602
Patch1603:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1603
Patch1604:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1604
Patch1605:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1605
Patch1606:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1606
Patch1607:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1607
Patch1608:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1608
Patch1609:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1609
Patch1610:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1610
Patch1611:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1611
Patch1612:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1612
Patch1613:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1613
Patch1614:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1614
Patch1615:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1615
Patch1616:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1616
Patch1617:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1617
Patch1618:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1618
Patch1619:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1619
Patch1620:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1620
Patch1621:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1621
Patch1622:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1622
Patch1623:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1623
Patch1624:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1624
Patch1625:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1625
Patch1626:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1626
Patch1627:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1627
Patch1628:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1628
Patch1629:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1629
Patch1630:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1630
Patch1631:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1631
Patch1632:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1632
Patch1633:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1633
Patch1634:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1634
Patch1635:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1635
Patch1636:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1636
Patch1637:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1637
Patch1638:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1638
Patch1639:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1639
Patch1640:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1640
Patch1641:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1641
Patch1642:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1642
Patch1643:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1643
Patch1644:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1644
Patch1645:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1645
Patch1646:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1646
Patch1647:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1647
Patch1648:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1648
Patch1649:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1649
Patch1650:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1650
Patch1651:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1651
Patch1652:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1652
Patch1653:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1653
Patch1654:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1654
Patch1655:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1655
Patch1656:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1656
Patch1657:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1657
Patch1658:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1658
Patch1659:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1659
Patch1660:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1660
Patch1661:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1661
Patch1662:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1662
Patch1663:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1663
Patch1664:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1664
Patch1665:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1665
Patch1666:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1666
Patch1667:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1667
Patch1668:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1668
Patch1669:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1669
Patch1670:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1670
Patch1671:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1671
Patch1672:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1672
Patch1673:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1673
Patch1674:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1674
Patch1675:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1675
Patch1676:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1676
Patch1677:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1677
Patch1678:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1678
Patch1679:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1679
Patch1680:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1680
Patch1681:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1681
Patch1682:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1682
Patch1683:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1683
Patch1684:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1684
Patch1685:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1685
Patch1686:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1686
Patch1687:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1687
Patch1688:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1688
Patch1689:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1689
Patch1690:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1690
Patch1691:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1691
Patch1692:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1692
Patch1693:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1693
Patch1694:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1694
Patch1695:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1695
Patch1696:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1696
Patch1697:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1697
Patch1698:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1698
Patch1699:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1699
Patch1700:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1700
Patch1701:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1701
Patch1702:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1702
Patch1703:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1703
Patch1704:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1704
Patch1705:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1705
Patch1706:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1706
Patch1707:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1707
Patch1708:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1708
Patch1709:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1709
Patch1710:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1710
Patch1711:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1711
Patch1712:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1712
Patch1713:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1713
Patch1714:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1714
Patch1715:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1715
Patch1716:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1716
Patch1717:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1717
Patch1718:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1718

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, ncurses
PreReq:       OpenPKG, openpkg >= 20160101, ncurses
%if "%{with_perl}" == "yes"
BuildPreReq:  perl
PreReq:       perl
%endif
%if "%{with_python}" == "yes"
BuildPreReq:  python
PreReq:       python
%endif
%if "%{with_tcl}" == "yes"
BuildPreReq:  tcl
PreReq:       tcl
%endif
%if "%{with_ruby}" == "yes"
BuildPreReq:  ruby
PreReq:       ruby
%endif

%description
    Vim (Vi Improved) is a text editor that is upwards compatible
    with the classical Unix Vi. It can be used to edit any ASCII
    text. It is especially useful for editing programs. Vim offers
    a lot of enhancements not available in the traditional Vi. For
    example, Vim has multi level undo, multi windows and buffers, syntax
    highlighting, command line editing, filename completion, on-line
    help, and visual selection.

%track
    prog vim = {
        version   = %{V_vl}
        url       = ftp://ftp.vim.org/pub/vim/unix/
        regex     = vim-(\d+.\d+)\.tar\.(gz|bz2)
    }
    prog vim:patchlevel = {
        version   = %{V_vl}.%{V_pl}
        url       = ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/
        regex     = (%{V_vl}\.\d+)
    }

%prep
    #   unpack base distribution parts
    %setup -q -c
    %patch -p0

    #   apply remaining single patches
    i=1
    while [ $i -le %{V_pl} ]; do
        cat $RPM_SOURCE_DIR/%{V_vl}.`echo $i | awk '{ printf("%04d", $0); }'` |\
        %{l_patch} -p0 -E -t -s >/dev/null 2>&1 || true
        i=`expr $i + 1`
    done

    #   adjust introduction text for OpenPKG branding
    %{l_shtool} subst \
        -e 's;Modified by;Packaged by;' \
        vim%{V_vs}/src/version.c

    #   adjust paths to global configuration files
    %{l_shtool} subst \
        -e 's;^/\/\/ \(#define SYS_VIMRC_FILE\).*$;\1 "%{l_prefix}/etc/vim/vimrc";' \
        -e 's;^/\/\/ \(#define SYS_GVIMRC_FILE\).*$;\1 "%{l_prefix}/etc/vim/gvimrc";' \
        vim%{V_vs}/src/feature.h

%if "%{with_python}" == "yes"
    #   fix Python includes
    %{l_shtool} subst \
        -e 's;PYTHON_CFLAGS=.*$;PYTHON_CFLAGS="`python-config --includes`";' \
        vim%{V_vs}/src/auto/configure
%endif

%build
    #   configure package
    cd vim%{V_vs}/src
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    GREP="grep" \
    ./configure \
        --prefix=%{l_prefix} \
        --mandir=%{l_prefix}/man \
        --with-local-dir=%{l_prefix} \
        --with-global-runtime=%{l_prefix}/lib/vim \
        --with-modified-by='%{l_openpkg_release}' \
        --with-tlib=ncurses \
        --without-x \
        --disable-gui \
%if "%{with_features}" == "huge"
        --with-features=huge \
%else
%if "%{with_features}" == "big"
        --with-features=big \
%else
%if "%{with_features}" == "small"
        --with-features=small \
%else
        --with-features=normal \
%endif
%endif
%endif
%if "%{with_multibyte}" == "yes"
        --enable-multibyte \
%endif
%if "%{with_perl}" == "yes"
        --enable-perlinterp \
%else
        --disable-perlinterp \
%endif
%if "%{with_python}" == "yes"
        --enable-pythoninterp \
        --with-python-config-dir=%{l_prefix}/lib/python/config \
%else
        --disable-pythoninterp \
%endif
%if "%{with_tcl}" == "yes"
        --enable-tclinterp \
%else
        --disable-tclinterp \
%endif
%if "%{with_ruby}" == "yes"
        --enable-rubyinterp \
%else
        --disable-rubyinterp \
%endif
%if "%{with_terminal}" == "yes"
        --enable-terminal \
%else
        --disable-terminal \
%endif
        --disable-nls
    %{l_shtool} subst \
        -e 's;^\(VIMRTDIR[^=]*=\).*;\1;' \
        Makefile

    #   build package
    %{l_make} %{l_mflags -O}

%install
    #   perform package installation procedure
    ( cd vim%{V_vs}/src
      %{l_make} %{l_mflags} install \
          prefix=$RPM_BUILD_ROOT%{l_prefix} \
          MANDIR=$RPM_BUILD_ROOT%{l_prefix}/man
    ) || exit $?

    #   strip down installation hierarchy
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/vim >/dev/null 2>&1 || true
    rm -f $RPM_BUILD_ROOT%{l_prefix}/bin/xxd
    rm -f $RPM_BUILD_ROOT%{l_prefix}/man/man1/xxd.1
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/share/vim/tools
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/share/vim/macros

    #   add links for program runtime variants
    for link in vi ex rview rvim view vimdiff; do
        rm -f $RPM_BUILD_ROOT%{l_prefix}/bin/$link
        ln $RPM_BUILD_ROOT%{l_prefix}/bin/vim \
           $RPM_BUILD_ROOT%{l_prefix}/bin/$link
        rm -f $RPM_BUILD_ROOT%{l_prefix}/man/man1/$link.1
        ln $RPM_BUILD_ROOT%{l_prefix}/man/man1/vim.1 \
           $RPM_BUILD_ROOT%{l_prefix}/man/man1/$link.1
    done

    #   create installation area for addon packages
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/lib/vim

    #   install run-command script
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE rc.vim} $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d/

    #   install default configuration
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/etc/vim
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE vimrc} $RPM_BUILD_ROOT%{l_prefix}/etc/vim/

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%config %{l_prefix}/etc/vim/vimrc'

%files -f files

%clean

%preun
    if [ $1 -eq 0 ]; then
        #   remove a (usually empty) "helptags" file of addon packages
        rm -f $RPM_INSTALL_PREFIX/lib/vim/doc/tags >/dev/null 2>&1 || true
    fi

