##
##  vim.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2016 OpenPKG Foundation e.V. <http://openpkg.net/>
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
%define       V_vl  7.4
%define       V_vs  74
%define       V_pl  1816

#   package information
Name:         vim
Summary:      The Vi (Improved) Text Editor
URL:          http://www.vim.org/
Vendor:       Bram Moolenaar et al.
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        CORE
Group:        Editor
License:      Charityware
Version:      %{V_vl}.%{V_pl}
Release:      20160502

#   package options
%option       with_features   normal
%option       with_multibyte  yes
%option       with_perl       no
%option       with_python     no
%option       with_tcl        no
%option       with_ruby       no
%option       with_shell      no

#   list of sources
Source0:      ftp://ftp.vim.org/pub/vim/unix/vim-%{V_vl}.tar.bz2
Source2:      rc.vim
Source3:      vimrc
Patch0:       vim.patch
Patch1:       vim.patch.shell
Patch101:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.001
Patch102:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.002
Patch103:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.003
Patch104:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.004
Patch105:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.005
Patch106:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.006
Patch107:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.007
Patch108:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.008
Patch109:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.009
Patch110:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.010
Patch111:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.011
Patch112:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.012
Patch113:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.013
Patch114:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.014
Patch115:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.015
Patch116:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.016
Patch117:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.017
Patch118:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.018
Patch119:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.019
Patch120:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.020
Patch121:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.021
Patch122:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.022
Patch123:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.023
Patch124:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.024
Patch125:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.025
Patch126:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.026
Patch127:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.027
Patch128:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.028
Patch129:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.029
Patch130:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.030
Patch131:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.031
Patch132:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.032
Patch133:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.033
Patch134:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.034
Patch135:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.035
Patch136:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.036
Patch137:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.037
Patch138:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.038
Patch139:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.039
Patch140:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.040
Patch141:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.041
Patch142:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.042
Patch143:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.043
Patch144:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.044
Patch145:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.045
Patch146:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.046
Patch147:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.047
Patch148:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.048
Patch149:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.049
Patch150:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.050
Patch151:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.051
Patch152:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.052
Patch153:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.053
Patch154:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.054
Patch155:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.055
Patch156:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.056
Patch157:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.057
Patch158:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.058
Patch159:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.059
Patch160:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.060
Patch161:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.061
Patch162:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.062
Patch163:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.063
Patch164:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.064
Patch165:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.065
Patch166:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.066
Patch167:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.067
Patch168:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.068
Patch169:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.069
Patch170:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.070
Patch171:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.071
Patch172:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.072
Patch173:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.073
Patch174:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.074
Patch175:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.075
Patch176:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.076
Patch177:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.077
Patch178:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.078
Patch179:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.079
Patch180:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.080
Patch181:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.081
Patch182:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.082
Patch183:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.083
Patch184:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.084
Patch185:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.085
Patch186:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.086
Patch187:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.087
Patch188:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.088
Patch189:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.089
Patch190:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.090
Patch191:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.091
Patch192:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.092
Patch193:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.093
Patch194:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.094
Patch195:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.095
Patch196:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.096
Patch197:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.097
Patch198:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.098
Patch199:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.099
Patch200:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.100
Patch201:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.101
Patch202:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.102
Patch203:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.103
Patch204:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.104
Patch205:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.105
Patch206:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.106
Patch207:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.107
Patch208:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.108
Patch209:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.109
Patch210:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.110
Patch211:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.111
Patch212:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.112
Patch213:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.113
Patch214:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.114
Patch215:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.115
Patch216:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.116
Patch217:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.117
Patch218:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.118
Patch219:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.119
Patch220:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.120
Patch221:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.121
Patch222:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.122
Patch223:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.123
Patch224:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.124
Patch225:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.125
Patch226:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.126
Patch227:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.127
Patch228:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.128
Patch229:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.129
Patch230:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.130
Patch231:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.131
Patch232:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.132
Patch233:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.133
Patch234:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.134
Patch235:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.135
Patch236:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.136
Patch237:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.137
Patch238:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.138
Patch239:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.139
Patch240:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.140
Patch241:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.141
Patch242:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.142
Patch243:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.143
Patch244:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.144
Patch245:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.145
Patch246:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.146
Patch247:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.147
Patch248:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.148
Patch249:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.149
Patch250:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.150
Patch251:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.151
Patch252:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.152
Patch253:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.153
Patch254:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.154
Patch255:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.155
Patch256:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.156
Patch257:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.157
Patch258:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.158
Patch259:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.159
Patch260:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.160
Patch261:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.161
Patch262:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.162
Patch263:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.163
Patch264:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.164
Patch265:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.165
Patch266:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.166
Patch267:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.167
Patch268:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.168
Patch269:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.169
Patch270:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.170
Patch271:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.171
Patch272:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.172
Patch273:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.173
Patch274:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.174
Patch275:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.175
Patch276:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.176
Patch277:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.177
Patch278:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.178
Patch279:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.179
Patch280:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.180
Patch281:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.181
Patch282:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.182
Patch283:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.183
Patch284:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.184
Patch285:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.185
Patch286:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.186
Patch287:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.187
Patch288:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.188
Patch289:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.189
Patch290:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.190
Patch291:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.191
Patch292:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.192
Patch293:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.193
Patch294:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.194
Patch295:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.195
Patch296:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.196
Patch297:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.197
Patch298:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.198
Patch299:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.199
Patch300:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.200
Patch301:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.201
Patch302:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.202
Patch303:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.203
Patch304:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.204
Patch305:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.205
Patch306:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.206
Patch307:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.207
Patch308:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.208
Patch309:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.209
Patch310:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.210
Patch311:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.211
Patch312:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.212
Patch313:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.213
Patch314:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.214
Patch315:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.215
Patch316:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.216
Patch317:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.217
Patch318:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.218
Patch319:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.219
Patch320:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.220
Patch321:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.221
Patch322:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.222
Patch323:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.223
Patch324:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.224
Patch325:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.225
Patch326:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.226
Patch327:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.227
Patch328:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.228
Patch329:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.229
Patch330:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.230
Patch331:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.231
Patch332:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.232
Patch333:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.233
Patch334:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.234
Patch335:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.235
Patch336:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.236
Patch337:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.237
Patch338:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.238
Patch339:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.239
Patch340:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.240
Patch341:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.241
Patch342:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.242
Patch343:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.243
Patch344:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.244
Patch345:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.245
Patch346:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.246
Patch347:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.247
Patch348:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.248
Patch349:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.249
Patch350:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.250
Patch351:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.251
Patch352:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.252
Patch353:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.253
Patch354:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.254
Patch355:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.255
Patch356:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.256
Patch357:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.257
Patch358:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.258
Patch359:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.259
Patch360:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.260
Patch361:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.261
Patch362:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.262
Patch363:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.263
Patch364:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.264
Patch365:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.265
Patch366:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.266
Patch367:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.267
Patch368:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.268
Patch369:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.269
Patch370:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.270
Patch371:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.271
Patch372:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.272
Patch373:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.273
Patch374:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.274
Patch375:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.275
Patch376:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.276
Patch377:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.277
Patch378:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.278
Patch379:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.279
Patch380:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.280
Patch381:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.281
Patch382:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.282
Patch383:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.283
Patch384:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.284
Patch385:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.285
Patch386:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.286
Patch387:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.287
Patch388:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.288
Patch389:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.289
Patch390:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.290
Patch391:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.291
Patch392:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.292
Patch393:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.293
Patch394:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.294
Patch395:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.295
Patch396:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.296
Patch397:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.297
Patch398:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.298
Patch399:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.299
Patch400:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.300
Patch401:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.301
Patch402:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.302
Patch403:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.303
Patch404:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.304
Patch405:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.305
Patch406:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.306
Patch407:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.307
Patch408:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.308
Patch409:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.309
Patch410:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.310
Patch411:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.311
Patch412:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.312
Patch413:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.313
Patch414:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.314
Patch415:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.315
Patch416:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.316
Patch417:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.317
Patch418:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.318
Patch419:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.319
Patch420:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.320
Patch421:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.321
Patch422:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.322
Patch423:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.323
Patch424:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.324
Patch425:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.325
Patch426:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.326
Patch427:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.327
Patch428:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.328
Patch429:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.329
Patch430:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.330
Patch431:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.331
Patch432:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.332
Patch433:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.333
Patch434:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.334
Patch435:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.335
Patch436:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.336
Patch437:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.337
Patch438:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.338
Patch439:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.339
Patch440:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.340
Patch441:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.341
Patch442:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.342
Patch443:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.343
Patch444:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.344
Patch445:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.345
Patch446:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.346
Patch447:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.347
Patch448:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.348
Patch449:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.349
Patch450:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.350
Patch451:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.351
Patch452:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.352
Patch453:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.353
Patch454:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.354
Patch455:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.355
Patch456:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.356
Patch457:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.357
Patch458:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.358
Patch459:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.359
Patch460:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.360
Patch461:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.361
Patch462:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.362
Patch463:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.363
Patch464:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.364
Patch465:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.365
Patch466:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.366
Patch467:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.367
Patch468:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.368
Patch469:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.369
Patch470:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.370
Patch471:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.371
Patch472:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.372
Patch473:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.373
Patch474:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.374
Patch475:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.375
Patch476:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.376
Patch477:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.377
Patch478:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.378
Patch479:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.379
Patch480:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.380
Patch481:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.381
Patch482:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.382
Patch483:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.383
Patch484:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.384
Patch485:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.385
Patch486:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.386
Patch487:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.387
Patch488:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.388
Patch489:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.389
Patch490:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.390
Patch491:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.391
Patch492:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.392
Patch493:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.393
Patch494:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.394
Patch495:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.395
Patch496:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.396
Patch497:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.397
Patch498:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.398
Patch499:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.399
Patch500:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.400
Patch501:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.401
Patch502:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.402
Patch503:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.403
Patch504:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.404
Patch505:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.405
Patch506:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.406
Patch507:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.407
Patch508:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.408
Patch509:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.409
Patch510:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.410
Patch511:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.411
Patch512:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.412
Patch513:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.413
Patch514:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.414
Patch515:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.415
Patch516:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.416
Patch517:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.417
Patch518:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.418
Patch519:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.419
Patch520:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.420
Patch521:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.421
Patch522:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.422
Patch523:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.423
Patch524:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.424
Patch525:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.425
Patch526:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.426
Patch527:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.427
Patch528:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.428
Patch529:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.429
Patch530:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.430
Patch531:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.431
Patch532:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.432
Patch533:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.433
Patch534:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.434
Patch535:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.435
Patch536:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.436
Patch537:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.437
Patch538:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.438
Patch539:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.439
Patch540:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.440
Patch541:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.441
Patch542:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.442
Patch543:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.443
Patch544:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.444
Patch545:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.445
Patch546:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.446
Patch547:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.447
Patch548:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.448
Patch549:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.449
Patch550:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.450
Patch551:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.451
Patch552:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.452
Patch553:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.453
Patch554:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.454
Patch555:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.455
Patch556:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.456
Patch557:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.457
Patch558:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.458
Patch559:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.459
Patch560:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.460
Patch561:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.461
Patch562:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.462
Patch563:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.463
Patch564:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.464
Patch565:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.465
Patch566:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.466
Patch567:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.467
Patch568:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.468
Patch569:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.469
Patch570:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.470
Patch571:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.471
Patch572:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.472
Patch573:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.473
Patch574:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.474
Patch575:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.475
Patch576:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.476
Patch577:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.477
Patch578:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.478
Patch579:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.479
Patch580:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.480
Patch581:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.481
Patch582:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.482
Patch583:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.483
Patch584:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.484
Patch585:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.485
Patch586:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.486
Patch587:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.487
Patch588:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.488
Patch589:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.489
Patch590:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.490
Patch591:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.491
Patch592:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.492
Patch593:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.493
Patch594:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.494
Patch595:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.495
Patch596:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.496
Patch597:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.497
Patch598:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.498
Patch599:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.499
Patch600:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.500
Patch601:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.501
Patch602:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.502
Patch603:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.503
Patch604:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.504
Patch605:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.505
Patch606:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.506
Patch607:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.507
Patch608:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.508
Patch609:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.509
Patch610:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.510
Patch611:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.511
Patch612:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.512
Patch613:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.513
Patch614:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.514
Patch615:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.515
Patch616:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.516
Patch617:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.517
Patch618:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.518
Patch619:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.519
Patch620:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.520
Patch621:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.521
Patch622:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.522
Patch623:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.523
Patch624:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.524
Patch625:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.525
Patch626:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.526
Patch627:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.527
Patch628:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.528
Patch629:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.529
Patch630:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.530
Patch631:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.531
Patch632:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.532
Patch633:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.533
Patch634:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.534
Patch635:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.535
Patch636:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.536
Patch637:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.537
Patch638:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.538
Patch639:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.539
Patch640:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.540
Patch641:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.541
Patch642:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.542
Patch643:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.543
Patch644:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.544
Patch645:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.545
Patch646:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.546
Patch647:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.547
Patch648:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.548
Patch649:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.549
Patch650:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.550
Patch651:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.551
Patch652:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.552
Patch653:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.553
Patch654:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.554
Patch655:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.555
Patch656:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.556
Patch657:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.557
Patch658:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.558
Patch659:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.559
Patch660:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.560
Patch661:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.561
Patch662:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.562
Patch663:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.563
Patch664:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.564
Patch665:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.565
Patch666:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.566
Patch667:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.567
Patch668:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.568
Patch669:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.569
Patch670:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.570
Patch671:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.571
Patch672:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.572
Patch673:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.573
Patch674:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.574
Patch675:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.575
Patch676:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.576
Patch677:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.577
Patch678:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.578
Patch679:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.579
Patch680:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.580
Patch681:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.581
Patch682:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.582
Patch683:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.583
Patch684:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.584
Patch685:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.585
Patch686:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.586
Patch687:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.587
Patch688:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.588
Patch689:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.589
Patch690:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.590
Patch691:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.591
Patch692:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.592
Patch693:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.593
Patch694:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.594
Patch695:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.595
Patch696:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.596
Patch697:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.597
Patch698:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.598
Patch699:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.599
Patch700:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.600
Patch701:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.601
Patch702:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.602
Patch703:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.603
Patch704:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.604
Patch705:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.605
Patch706:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.606
Patch707:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.607
Patch708:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.608
Patch709:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.609
Patch710:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.610
Patch711:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.611
Patch712:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.612
Patch713:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.613
Patch714:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.614
Patch715:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.615
Patch716:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.616
Patch717:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.617
Patch718:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.618
Patch719:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.619
Patch720:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.620
Patch721:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.621
Patch722:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.622
Patch723:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.623
Patch724:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.624
Patch725:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.625
Patch726:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.626
Patch727:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.627
Patch728:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.628
Patch729:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.629
Patch730:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.630
Patch731:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.631
Patch732:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.632
Patch733:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.633
Patch734:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.634
Patch735:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.635
Patch736:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.636
Patch737:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.637
Patch738:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.638
Patch739:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.639
Patch740:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.640
Patch741:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.641
Patch742:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.642
Patch743:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.643
Patch744:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.644
Patch745:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.645
Patch746:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.646
Patch747:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.647
Patch748:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.648
Patch749:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.649
Patch750:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.650
Patch751:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.651
Patch752:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.652
Patch753:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.653
Patch754:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.654
Patch755:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.655
Patch756:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.656
Patch757:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.657
Patch758:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.658
Patch759:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.659
Patch760:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.660
Patch761:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.661
Patch762:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.662
Patch763:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.663
Patch764:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.664
Patch765:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.665
Patch766:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.666
Patch767:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.667
Patch768:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.668
Patch769:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.669
Patch770:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.670
Patch771:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.671
Patch772:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.672
Patch773:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.673
Patch774:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.674
Patch775:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.675
Patch776:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.676
Patch777:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.677
Patch778:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.678
Patch779:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.679
Patch780:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.680
Patch781:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.681
Patch782:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.682
Patch783:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.683
Patch784:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.684
Patch785:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.685
Patch786:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.686
Patch787:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.687
Patch788:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.688
Patch789:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.689
Patch790:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.690
Patch791:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.691
Patch792:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.692
Patch793:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.693
Patch794:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.694
Patch795:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.695
Patch796:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.696
Patch797:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.697
Patch798:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.698
Patch799:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.699
Patch800:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.700
Patch801:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.701
Patch802:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.702
Patch803:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.703
Patch804:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.704
Patch805:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.705
Patch806:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.706
Patch807:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.707
Patch808:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.708
Patch809:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.709
Patch810:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.710
Patch811:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.711
Patch812:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.712
Patch813:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.713
Patch814:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.714
Patch815:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.715
Patch816:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.716
Patch817:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.717
Patch818:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.718
Patch819:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.719
Patch820:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.720
Patch821:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.721
Patch822:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.722
Patch823:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.723
Patch824:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.724
Patch825:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.725
Patch826:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.726
Patch827:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.727
Patch828:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.728
Patch829:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.729
Patch830:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.730
Patch831:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.731
Patch832:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.732
Patch833:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.733
Patch834:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.734
Patch835:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.735
Patch836:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.736
Patch837:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.737
Patch838:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.738
Patch839:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.739
Patch840:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.740
Patch841:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.741
Patch842:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.742
Patch843:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.743
Patch844:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.744
Patch845:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.745
Patch846:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.746
Patch847:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.747
Patch848:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.748
Patch849:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.749
Patch850:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.750
Patch851:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.751
Patch852:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.752
Patch853:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.753
Patch854:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.754
Patch855:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.755
Patch856:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.756
Patch857:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.757
Patch858:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.758
Patch859:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.759
Patch860:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.760
Patch861:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.761
Patch862:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.762
Patch863:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.763
Patch864:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.764
Patch865:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.765
Patch866:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.766
Patch867:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.767
Patch868:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.768
Patch869:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.769
Patch870:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.770
Patch871:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.771
Patch872:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.772
Patch873:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.773
Patch874:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.774
Patch875:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.775
Patch876:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.776
Patch877:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.777
Patch878:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.778
Patch879:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.779
Patch880:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.780
Patch881:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.781
Patch882:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.782
Patch883:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.783
Patch884:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.784
Patch885:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.785
Patch886:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.786
Patch887:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.787
Patch888:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.788
Patch889:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.789
Patch890:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.790
Patch891:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.791
Patch892:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.792
Patch893:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.793
Patch894:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.794
Patch895:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.795
Patch896:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.796
Patch897:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.797
Patch898:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.798
Patch899:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.799
Patch900:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.800
Patch901:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.801
Patch902:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.802
Patch903:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.803
Patch904:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.804
Patch905:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.805
Patch906:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.806
Patch907:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.807
Patch908:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.808
Patch909:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.809
Patch910:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.810
Patch911:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.811
Patch912:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.812
Patch913:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.813
Patch914:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.814
Patch915:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.815
Patch916:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.816
Patch917:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.817
Patch918:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.818
Patch919:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.819
Patch920:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.820
Patch921:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.821
Patch922:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.822
Patch923:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.823
Patch924:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.824
Patch925:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.825
Patch926:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.826
Patch927:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.827
Patch928:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.828
Patch929:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.829
Patch930:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.830
Patch931:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.831
Patch932:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.832
Patch933:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.833
Patch934:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.834
Patch935:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.835
Patch936:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.836
Patch937:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.837
Patch938:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.838
Patch939:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.839
Patch940:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.840
Patch941:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.841
Patch942:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.842
Patch943:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.843
Patch944:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.844
Patch945:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.845
Patch946:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.846
Patch947:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.847
Patch948:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.848
Patch949:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.849
Patch950:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.850
Patch951:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.851
Patch952:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.852
Patch953:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.853
Patch954:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.854
Patch955:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.855
Patch956:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.856
Patch957:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.857
Patch958:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.858
Patch959:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.859
Patch960:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.860
Patch961:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.861
Patch962:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.862
Patch963:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.863
Patch964:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.864
Patch965:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.865
Patch966:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.866
Patch967:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.867
Patch968:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.868
Patch969:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.869
Patch970:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.870
Patch971:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.871
Patch972:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.872
Patch973:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.873
Patch974:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.874
Patch975:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.875
Patch976:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.876
Patch977:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.877
Patch978:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.878
Patch979:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.879
Patch980:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.880
Patch981:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.881
Patch982:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.882
Patch983:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.883
Patch984:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.884
Patch985:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.885
Patch986:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.886
Patch987:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.887
Patch988:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.888
Patch989:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.889
Patch990:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.890
Patch991:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.891
Patch992:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.892
Patch993:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.893
Patch994:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.894
Patch995:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.895
Patch996:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.896
Patch997:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.897
Patch998:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.898
Patch999:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.899
Patch1000:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.900
Patch1001:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.901
Patch1002:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.902
Patch1003:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.903
Patch1004:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.904
Patch1005:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.905
Patch1006:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.906
Patch1007:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.907
Patch1008:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.908
Patch1009:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.909
Patch1010:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.910
Patch1011:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.911
Patch1012:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.912
Patch1013:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.913
Patch1014:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.914
Patch1015:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.915
Patch1016:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.916
Patch1017:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.917
Patch1018:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.918
Patch1019:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.919
Patch1020:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.920
Patch1021:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.921
Patch1022:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.922
Patch1023:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.923
Patch1024:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.924
Patch1025:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.925
Patch1026:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.926
Patch1027:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.927
Patch1028:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.928
Patch1029:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.929
Patch1030:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.930
Patch1031:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.931
Patch1032:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.932
Patch1033:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.933
Patch1034:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.934
Patch1035:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.935
Patch1036:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.936
Patch1037:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.937
Patch1038:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.938
Patch1039:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.939
Patch1040:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.940
Patch1041:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.941
Patch1042:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.942
Patch1043:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.943
Patch1044:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.944
Patch1045:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.945
Patch1046:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.946
Patch1047:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.947
Patch1048:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.948
Patch1049:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.949
Patch1050:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.950
Patch1051:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.951
Patch1052:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.952
Patch1053:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.953
Patch1054:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.954
Patch1055:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.955
Patch1056:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.956
Patch1057:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.957
Patch1058:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.958
Patch1059:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.959
Patch1060:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.960
Patch1061:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.961
Patch1062:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.962
Patch1063:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.963
Patch1064:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.964
Patch1065:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.965
Patch1066:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.966
Patch1067:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.967
Patch1068:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.968
Patch1069:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.969
Patch1070:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.970
Patch1071:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.971
Patch1072:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.972
Patch1073:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.973
Patch1074:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.974
Patch1075:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.975
Patch1076:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.976
Patch1077:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.977
Patch1078:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.978
Patch1079:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.979
Patch1080:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.980
Patch1081:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.981
Patch1082:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.982
Patch1083:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.983
Patch1084:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.984
Patch1085:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.985
Patch1086:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.986
Patch1087:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.987
Patch1088:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.988
Patch1089:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.989
Patch1090:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.990
Patch1091:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.991
Patch1092:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.992
Patch1093:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.993
Patch1094:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.994
Patch1095:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.995
Patch1096:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.996
Patch1097:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.997
Patch1098:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.998
Patch1099:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.999
Patch1100:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1000
Patch1101:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1001
Patch1102:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1002
Patch1103:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1003
Patch1104:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1004
Patch1105:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1005
Patch1106:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1006
Patch1107:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1007
Patch1108:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1008
Patch1109:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1009
Patch1110:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1010
Patch1111:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1011
Patch1112:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1012
Patch1113:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1013
Patch1114:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1014
Patch1115:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1015
Patch1116:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1016
Patch1117:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1017
Patch1118:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1018
Patch1119:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1019
Patch1120:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1020
Patch1121:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1021
Patch1122:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1022
Patch1123:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1023
Patch1124:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1024
Patch1125:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1025
Patch1126:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1026
Patch1127:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1027
Patch1128:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1028
Patch1129:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1029
Patch1130:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1030
Patch1131:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1031
Patch1132:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1032
Patch1133:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1033
Patch1134:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1034
Patch1135:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1035
Patch1136:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1036
Patch1137:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1037
Patch1138:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1038
Patch1139:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1039
Patch1140:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1040
Patch1141:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1041
Patch1142:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1042
Patch1143:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1043
Patch1144:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1044
Patch1145:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1045
Patch1146:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1046
Patch1147:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1047
Patch1148:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1048
Patch1149:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1049
Patch1150:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1050
Patch1151:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1051
Patch1152:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1052
Patch1153:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1053
Patch1154:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1054
Patch1155:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1055
Patch1156:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1056
Patch1157:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1057
Patch1158:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1058
Patch1159:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1059
Patch1160:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1060
Patch1161:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1061
Patch1162:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1062
Patch1163:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1063
Patch1164:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1064
Patch1165:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1065
Patch1166:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1066
Patch1167:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1067
Patch1168:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1068
Patch1169:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1069
Patch1170:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1070
Patch1171:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1071
Patch1172:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1072
Patch1173:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1073
Patch1174:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1074
Patch1175:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1075
Patch1176:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1076
Patch1177:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1077
Patch1178:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1078
Patch1179:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1079
Patch1180:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1080
Patch1181:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1081
Patch1182:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1082
Patch1183:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1083
Patch1184:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1084
Patch1185:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1085
Patch1186:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1086
Patch1187:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1087
Patch1188:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1088
Patch1189:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1089
Patch1190:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1090
Patch1191:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1091
Patch1192:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1092
Patch1193:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1093
Patch1194:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1094
Patch1195:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1095
Patch1196:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1096
Patch1197:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1097
Patch1198:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1098
Patch1199:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1099
Patch1200:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1100
Patch1201:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1101
Patch1202:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1102
Patch1203:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1103
Patch1204:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1104
Patch1205:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1105
Patch1206:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1106
Patch1207:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1107
Patch1208:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1108
Patch1209:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1109
Patch1210:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1110
Patch1211:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1111
Patch1212:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1112
Patch1213:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1113
Patch1214:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1114
Patch1215:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1115
Patch1216:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1116
Patch1217:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1117
Patch1218:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1118
Patch1219:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1119
Patch1220:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1120
Patch1221:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1121
Patch1222:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1122
Patch1223:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1123
Patch1224:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1124
Patch1225:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1125
Patch1226:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1126
Patch1227:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1127
Patch1228:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1128
Patch1229:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1129
Patch1230:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1130
Patch1231:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1131
Patch1232:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1132
Patch1233:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1133
Patch1234:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1134
Patch1235:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1135
Patch1236:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1136
Patch1237:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1137
Patch1238:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1138
Patch1239:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1139
Patch1240:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1140
Patch1241:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1141
Patch1242:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1142
Patch1243:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1143
Patch1244:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1144
Patch1245:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1145
Patch1246:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1146
Patch1247:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1147
Patch1248:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1148
Patch1249:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1149
Patch1250:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1150
Patch1251:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1151
Patch1252:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1152
Patch1253:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1153
Patch1254:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1154
Patch1255:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1155
Patch1256:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1156
Patch1257:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1157
Patch1258:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1158
Patch1259:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1159
Patch1260:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1160
Patch1261:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1161
Patch1262:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1162
Patch1263:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1163
Patch1264:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1164
Patch1265:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1165
Patch1266:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1166
Patch1267:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1167
Patch1268:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1168
Patch1269:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1169
Patch1270:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1170
Patch1271:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1171
Patch1272:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1172
Patch1273:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1173
Patch1274:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1174
Patch1275:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1175
Patch1276:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1176
Patch1277:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1177
Patch1278:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1178
Patch1279:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1179
Patch1280:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1180
Patch1281:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1181
Patch1282:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1182
Patch1283:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1183
Patch1284:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1184
Patch1285:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1185
Patch1286:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1186
Patch1287:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1187
Patch1288:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1188
Patch1289:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1189
Patch1290:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1190
Patch1291:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1191
Patch1292:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1192
Patch1293:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1193
Patch1294:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1194
Patch1295:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1195
Patch1296:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1196
Patch1297:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1197
Patch1298:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1198
Patch1299:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1199
Patch1300:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1200
Patch1301:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1201
Patch1302:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1202
Patch1303:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1203
Patch1304:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1204
Patch1305:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1205
Patch1306:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1206
Patch1307:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1207
Patch1308:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1208
Patch1309:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1209
Patch1310:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1210
Patch1311:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1211
Patch1312:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1212
Patch1313:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1213
Patch1314:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1214
Patch1315:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1215
Patch1316:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1216
Patch1317:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1217
Patch1318:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1218
Patch1319:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1219
Patch1320:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1220
Patch1321:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1221
Patch1322:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1222
Patch1323:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1223
Patch1324:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1224
Patch1325:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1225
Patch1326:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1226
Patch1327:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1227
Patch1328:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1228
Patch1329:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1229
Patch1330:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1230
Patch1331:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1231
Patch1332:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1232
Patch1333:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1233
Patch1334:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1234
Patch1335:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1235
Patch1336:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1236
Patch1337:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1237
Patch1338:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1238
Patch1339:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1239
Patch1340:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1240
Patch1341:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1241
Patch1342:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1242
Patch1343:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1243
Patch1344:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1244
Patch1345:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1245
Patch1346:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1246
Patch1347:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1247
Patch1348:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1248
Patch1349:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1249
Patch1350:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1250
Patch1351:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1251
Patch1352:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1252
Patch1353:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1253
Patch1354:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1254
Patch1355:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1255
Patch1356:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1256
Patch1357:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1257
Patch1358:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1258
Patch1359:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1259
Patch1360:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1260
Patch1361:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1261
Patch1362:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1262
Patch1363:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1263
Patch1364:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1264
Patch1365:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1265
Patch1366:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1266
Patch1367:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1267
Patch1368:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1268
Patch1369:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1269
Patch1370:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1270
Patch1371:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1271
Patch1372:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1272
Patch1373:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1273
Patch1374:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1274
Patch1375:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1275
Patch1376:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1276
Patch1377:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1277
Patch1378:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1278
Patch1379:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1279
Patch1380:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1280
Patch1381:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1281
Patch1382:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1282
Patch1383:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1283
Patch1384:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1284
Patch1385:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1285
Patch1386:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1286
Patch1387:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1287
Patch1388:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1288
Patch1389:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1289
Patch1390:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1290
Patch1391:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1291
Patch1392:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1292
Patch1393:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1293
Patch1394:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1294
Patch1395:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1295
Patch1396:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1296
Patch1397:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1297
Patch1398:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1298
Patch1399:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1299
Patch1400:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1300
Patch1401:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1301
Patch1402:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1302
Patch1403:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1303
Patch1404:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1304
Patch1405:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1305
Patch1406:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1306
Patch1407:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1307
Patch1408:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1308
Patch1409:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1309
Patch1410:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1310
Patch1411:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1311
Patch1412:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1312
Patch1413:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1313
Patch1414:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1314
Patch1415:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1315
Patch1416:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1316
Patch1417:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1317
Patch1418:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1318
Patch1419:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1319
Patch1420:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1320
Patch1421:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1321
Patch1422:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1322
Patch1423:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1323
Patch1424:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1324
Patch1425:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1325
Patch1426:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1326
Patch1427:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1327
Patch1428:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1328
Patch1429:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1329
Patch1430:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1330
Patch1431:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1331
Patch1432:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1332
Patch1433:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1333
Patch1434:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1334
Patch1435:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1335
Patch1436:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1336
Patch1437:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1337
Patch1438:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1338
Patch1439:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1339
Patch1440:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1340
Patch1441:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1341
Patch1442:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1342
Patch1443:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1343
Patch1444:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1344
Patch1445:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1345
Patch1446:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1346
Patch1447:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1347
Patch1448:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1348
Patch1449:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1349
Patch1450:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1350
Patch1451:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1351
Patch1452:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1352
Patch1453:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1353
Patch1454:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1354
Patch1455:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1355
Patch1456:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1356
Patch1457:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1357
Patch1458:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1358
Patch1459:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1359
Patch1460:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1360
Patch1461:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1361
Patch1462:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1362
Patch1463:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1363
Patch1464:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1364
Patch1465:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1365
Patch1466:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1366
Patch1467:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1367
Patch1468:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1368
Patch1469:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1369
Patch1470:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1370
Patch1471:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1371
Patch1472:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1372
Patch1473:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1373
Patch1474:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1374
Patch1475:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1375
Patch1476:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1376
Patch1477:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1377
Patch1478:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1378
Patch1479:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1379
Patch1480:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1380
Patch1481:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1381
Patch1482:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1382
Patch1483:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1383
Patch1484:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1384
Patch1485:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1385
Patch1486:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1386
Patch1487:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1387
Patch1488:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1388
Patch1489:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1389
Patch1490:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1390
Patch1491:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1391
Patch1492:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1392
Patch1493:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1393
Patch1494:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1394
Patch1495:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1395
Patch1496:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1396
Patch1497:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1397
Patch1498:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1398
Patch1499:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1399
Patch1500:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1400
Patch1501:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1401
Patch1502:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1402
Patch1503:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1403
Patch1504:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1404
Patch1505:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1405
Patch1506:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1406
Patch1507:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1407
Patch1508:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1408
Patch1509:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1409
Patch1510:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1410
Patch1511:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1411
Patch1512:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1412
Patch1513:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1413
Patch1514:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1414
Patch1515:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1415
Patch1516:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1416
Patch1517:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1417
Patch1518:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1418
Patch1519:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1419
Patch1520:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1420
Patch1521:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1421
Patch1522:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1422
Patch1523:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1423
Patch1524:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1424
Patch1525:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1425
Patch1526:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1426
Patch1527:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1427
Patch1528:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1428
Patch1529:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1429
Patch1530:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1430
Patch1531:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1431
Patch1532:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1432
Patch1533:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1433
Patch1534:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1434
Patch1535:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1435
Patch1536:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1436
Patch1537:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1437
Patch1538:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1438
Patch1539:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1439
Patch1540:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1440
Patch1541:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1441
Patch1542:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1442
Patch1543:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1443
Patch1544:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1444
Patch1545:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1445
Patch1546:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1446
Patch1547:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1447
Patch1548:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1448
Patch1549:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1449
Patch1550:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1450
Patch1551:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1451
Patch1552:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1452
Patch1553:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1453
Patch1554:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1454
Patch1555:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1455
Patch1556:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1456
Patch1557:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1457
Patch1558:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1458
Patch1559:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1459
Patch1560:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1460
Patch1561:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1461
Patch1562:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1462
Patch1563:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1463
Patch1564:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1464
Patch1565:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1465
Patch1566:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1466
Patch1567:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1467
Patch1568:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1468
Patch1569:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1469
Patch1570:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1470
Patch1571:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1471
Patch1572:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1472
Patch1573:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1473
Patch1574:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1474
Patch1575:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1475
Patch1576:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1476
Patch1577:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1477
Patch1578:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1478
Patch1579:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1479
Patch1580:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1480
Patch1581:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1481
Patch1582:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1482
Patch1583:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1483
Patch1584:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1484
Patch1585:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1485
Patch1586:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1486
Patch1587:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1487
Patch1588:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1488
Patch1589:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1489
Patch1590:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1490
Patch1591:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1491
Patch1592:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1492
Patch1593:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1493
Patch1594:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1494
Patch1595:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1495
Patch1596:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1496
Patch1597:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1497
Patch1598:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1498
Patch1599:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1499
Patch1600:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1500
Patch1601:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1501
Patch1602:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1502
Patch1603:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1503
Patch1604:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1504
Patch1605:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1505
Patch1606:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1506
Patch1607:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1507
Patch1608:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1508
Patch1609:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1509
Patch1610:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1510
Patch1611:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1511
Patch1612:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1512
Patch1613:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1513
Patch1614:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1514
Patch1615:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1515
Patch1616:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1516
Patch1617:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1517
Patch1618:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1518
Patch1619:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1519
Patch1620:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1520
Patch1621:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1521
Patch1622:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1522
Patch1623:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1523
Patch1624:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1524
Patch1625:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1525
Patch1626:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1526
Patch1627:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1527
Patch1628:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1528
Patch1629:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1529
Patch1630:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1530
Patch1631:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1531
Patch1632:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1532
Patch1633:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1533
Patch1634:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1534
Patch1635:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1535
Patch1636:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1536
Patch1637:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1537
Patch1638:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1538
Patch1639:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1539
Patch1640:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1540
Patch1641:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1541
Patch1642:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1542
Patch1643:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1543
Patch1644:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1544
Patch1645:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1545
Patch1646:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1546
Patch1647:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1547
Patch1648:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1548
Patch1649:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1549
Patch1650:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1550
Patch1651:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1551
Patch1652:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1552
Patch1653:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1553
Patch1654:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1554
Patch1655:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1555
Patch1656:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1556
Patch1657:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1557
Patch1658:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1558
Patch1659:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1559
Patch1660:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1560
Patch1661:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1561
Patch1662:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1562
Patch1663:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1563
Patch1664:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1564
Patch1665:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1565
Patch1666:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1566
Patch1667:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1567
Patch1668:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1568
Patch1669:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1569
Patch1670:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1570
Patch1671:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1571
Patch1672:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1572
Patch1673:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1573
Patch1674:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1574
Patch1675:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1575
Patch1676:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1576
Patch1677:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1577
Patch1678:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1578
Patch1679:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1579
Patch1680:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1580
Patch1681:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1581
Patch1682:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1582
Patch1683:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1583
Patch1684:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1584
Patch1685:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1585
Patch1686:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1586
Patch1687:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1587
Patch1688:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1588
Patch1689:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1589
Patch1690:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1590
Patch1691:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1591
Patch1692:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1592
Patch1693:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1593
Patch1694:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1594
Patch1695:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1595
Patch1696:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1596
Patch1697:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1597
Patch1698:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1598
Patch1699:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1599
Patch1700:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1600
Patch1701:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1601
Patch1702:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1602
Patch1703:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1603
Patch1704:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1604
Patch1705:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1605
Patch1706:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1606
Patch1707:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1607
Patch1708:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1608
Patch1709:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1609
Patch1710:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1610
Patch1711:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1611
Patch1712:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1612
Patch1713:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1613
Patch1714:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1614
Patch1715:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1615
Patch1716:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1616
Patch1717:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1617
Patch1718:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1618
Patch1719:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1619
Patch1720:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1620
Patch1721:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1621
Patch1722:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1622
Patch1723:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1623
Patch1724:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1624
Patch1725:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1625
Patch1726:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1626
Patch1727:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1627
Patch1728:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1628
Patch1729:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1629
Patch1730:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1630
Patch1731:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1631
Patch1732:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1632
Patch1733:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1633
Patch1734:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1634
Patch1735:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1635
Patch1736:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1636
Patch1737:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1637
Patch1738:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1638
Patch1739:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1639
Patch1740:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1640
Patch1741:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1641
Patch1742:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1642
Patch1743:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1643
Patch1744:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1644
Patch1745:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1645
Patch1746:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1646
Patch1747:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1647
Patch1748:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1648
Patch1749:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1649
Patch1750:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1650
Patch1751:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1651
Patch1752:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1652
Patch1753:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1653
Patch1754:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1654
Patch1755:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1655
Patch1756:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1656
Patch1757:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1657
Patch1758:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1658
Patch1759:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1659
Patch1760:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1660
Patch1761:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1661
Patch1762:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1662
Patch1763:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1663
Patch1764:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1664
Patch1765:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1665
Patch1766:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1666
Patch1767:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1667
Patch1768:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1668
Patch1769:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1669
Patch1770:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1670
Patch1771:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1671
Patch1772:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1672
Patch1773:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1673
Patch1774:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1674
Patch1775:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1675
Patch1776:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1676
Patch1777:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1677
Patch1778:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1678
Patch1779:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1679
Patch1780:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1680
Patch1781:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1681
Patch1782:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1682
Patch1783:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1683
Patch1784:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1684
Patch1785:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1685
Patch1786:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1686
Patch1787:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1687
Patch1788:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1688
Patch1789:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1689
Patch1790:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1690
Patch1791:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1691
Patch1792:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1692
Patch1793:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1693
Patch1794:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1694
Patch1795:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1695
Patch1796:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1696
Patch1797:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1697
Patch1798:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1698
Patch1799:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1699
Patch1800:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1700
Patch1801:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1701
Patch1802:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1702
Patch1803:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1703
Patch1804:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1704
Patch1805:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1705
Patch1806:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1706
Patch1807:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1707
Patch1808:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1708
Patch1809:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1709
Patch1810:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1710
Patch1811:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1711
Patch1812:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1712
Patch1813:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1713
Patch1814:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1714
Patch1815:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1715
Patch1816:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1716
Patch1817:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1717
Patch1818:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1718
Patch1819:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1719
Patch1820:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1720
Patch1821:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1721
Patch1822:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1722
Patch1823:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1723
Patch1824:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1724
Patch1825:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1725
Patch1826:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1726
Patch1827:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1727
Patch1828:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1728
Patch1829:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1729
Patch1830:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1730
Patch1831:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1731
Patch1832:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1732
Patch1833:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1733
Patch1834:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1734
Patch1835:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1735
Patch1836:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1736
Patch1837:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1737
Patch1838:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1738
Patch1839:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1739
Patch1840:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1740
Patch1841:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1741
Patch1842:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1742
Patch1843:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1743
Patch1844:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1744
Patch1845:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1745
Patch1846:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1746
Patch1847:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1747
Patch1848:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1748
Patch1849:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1749
Patch1850:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1750
Patch1851:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1751
Patch1852:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1752
Patch1853:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1753
Patch1854:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1754
Patch1855:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1755
Patch1856:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1756
Patch1857:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1757
Patch1858:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1758
Patch1859:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1759
Patch1860:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1760
Patch1861:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1761
Patch1862:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1762
Patch1863:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1763
Patch1864:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1764
Patch1865:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1765
Patch1866:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1766
Patch1867:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1767
Patch1868:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1768
Patch1869:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1769
Patch1870:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1770
Patch1871:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1771
Patch1872:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1772
Patch1873:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1773
Patch1874:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1774
Patch1875:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1775
Patch1876:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1776
Patch1877:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1777
Patch1878:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1778
Patch1879:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1779
Patch1880:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1780
Patch1881:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1781
Patch1882:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1782
Patch1883:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1783
Patch1884:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1784
Patch1885:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1785
Patch1886:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1786
Patch1887:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1787
Patch1888:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1788
Patch1889:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1789
Patch1890:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1790
Patch1891:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1791
Patch1892:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1792
Patch1893:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1793
Patch1894:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1794
Patch1895:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1795
Patch1896:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1796
Patch1897:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1797
Patch1898:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1798
Patch1899:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1799
Patch1900:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1800
Patch1901:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1801
Patch1902:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1802
Patch1903:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1803
Patch1904:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1804
Patch1905:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1805
Patch1906:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1806
Patch1907:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1807
Patch1908:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1808
Patch1909:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1809
Patch1910:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1810
Patch1911:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1811
Patch1912:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1812
Patch1913:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1813
Patch1914:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1814
Patch1915:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1815
Patch1916:    ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.1816

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20140101, ncurses
PreReq:       OpenPKG, openpkg >= 20140101, ncurses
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
%if "%{with_shell}" == "yes"
BuildPreReq:  autoconf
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
%if "%{with_shell}" == "yes"
    %patch -p0 -d vim%{V_vs} -P 1
%endif

    #   apply bundle patchsets
    #   for patchset in 001-100; do
    #       %{l_gzip} -d -c $RPM_SOURCE_DIR/%{V_vl}.$patchset.gz |\
    #       %{l_patch} -p0 -E -t -s >/dev/null 2>&1 || true
    #   done

    #   apply remaining single patches
    i=1
    while [ $i -le %{V_pl} ]; do
        cat $RPM_SOURCE_DIR/%{V_vl}.`echo $i | awk '{ printf("%03d", $0); }'` |\
        %{l_patch} -p0 -E -t -s >/dev/null 2>&1 || true
        i=`expr $i + 1`
    done

    #   adjust introduction text for OpenPKG branding
    %{l_shtool} subst \
        -e 's;Modified by;Packaged by;' \
        vim%{V_vs}/src/version.c

    #   adjust paths to global configuration files
    %{l_shtool} subst \
        -e 's;^/\* \(#define SYS_VIMRC_FILE\).*$;\1 "%{l_prefix}/etc/vim/vimrc";' \
        -e 's;^/\* \(#define SYS_GVIMRC_FILE\).*$;\1 "%{l_prefix}/etc/vim/gvimrc";' \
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
%if "%{with_shell}" == "yes"
    %{l_make} %{l_mflags} autoconf
%endif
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

