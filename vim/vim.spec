##
##  vim.spec -- OpenPKG RPM Specification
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

#   package versions
%define       V_vl  6.2
%define       V_vs  62
%define       V_pl  532

#   package information
Name:         vim
Summary:      The Vi (Improved) Text Editor
URL:          http://www.vim.org/
Vendor:       Bram Moolenaar et al.
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        CORE
Group:        Editor
License:      Charityware
Version:      %{V_vl}.%{V_pl}
Release:      20040505

#   package options
%option       with_x11        no
%option       with_features   normal
%option       with_multibyte  no
%option       with_perl       no
%option       with_python     no

#   list of sources
Source0:      ftp://ftp.vim.org/pub/vim/unix/vim-%{V_vl}-src1.tar.gz
Source1:      ftp://ftp.vim.org/pub/vim/unix/vim-%{V_vl}-src2.tar.gz
Source2:      ftp://ftp.vim.org/pub/vim/unix/vim-%{V_vl}-rt1.tar.gz
Source3:      ftp://ftp.vim.org/pub/vim/unix/vim-%{V_vl}-rt2.tar.gz
Source4:      rc.vim
Patch0:       vim.patch
Patch1:       ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.001
Patch2:       ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.002
Patch3:       ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.003
Patch4:       ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.004
Patch5:       ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.005
Patch6:       ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.006
Patch7:       ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.007
Patch8:       ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.008
Patch9:       ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.009
Patch10:      ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.010
Patch11:      ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.011
Patch12:      ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.012
Patch13:      ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.013
Patch14:      ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.014
Patch15:      ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.015
Patch16:      ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.016
Patch17:      ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.017
Patch18:      ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.018
Patch19:      ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.019
Patch20:      ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.020
Patch21:      ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.021
Patch22:      ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.022
Patch23:      ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.023
Patch24:      ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.024
Patch25:      ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.025
Patch26:      ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.026
Patch27:      ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.027
Patch28:      ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.028
Patch29:      ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.029
Patch30:      ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.030
Patch31:      ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.031
Patch32:      ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.032
Patch33:      ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.033
Patch34:      ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.034
Patch35:      ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.035
Patch36:      ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.036
Patch37:      ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.037
Patch38:      ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.038
Patch39:      ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.039
Patch40:      ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.040
Patch41:      ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.041
Patch42:      ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.042
Patch43:      ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.043
Patch44:      ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.044
Patch45:      ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.045
Patch46:      ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.046
Patch47:      ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.047
Patch48:      ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.048
Patch49:      ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.049
Patch50:      ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.050
Patch51:      ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.051
Patch52:      ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.052
Patch53:      ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.053
Patch54:      ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.054
Patch55:      ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.055
Patch56:      ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.056
Patch57:      ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.057
Patch58:      ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.058
Patch59:      ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.059
Patch60:      ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.060
Patch61:      ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.061
Patch62:      ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.062
Patch63:      ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.063
Patch64:      ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.064
Patch65:      ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.065
Patch66:      ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.066
Patch67:      ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.067
Patch68:      ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.068
Patch69:      ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.069
Patch70:      ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.070
Patch71:      ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.071
Patch72:      ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.072
Patch73:      ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.073
Patch74:      ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.074
Patch75:      ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.075
Patch76:      ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.076
Patch77:      ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.077
Patch78:      ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.078
Patch79:      ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.079
Patch80:      ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.080
Patch81:      ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.081
Patch82:      ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.082
Patch83:      ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.083
Patch84:      ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.084
Patch85:      ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.085
Patch86:      ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.086
Patch87:      ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.087
Patch88:      ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.088
Patch89:      ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.089
Patch90:      ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.090
Patch91:      ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.091
Patch92:      ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.092
Patch93:      ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.093
Patch94:      ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.094
Patch95:      ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.095
Patch96:      ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.096
Patch97:      ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.097
Patch98:      ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.098
Patch99:      ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.099
Patch100:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.100
Patch101:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.101
Patch102:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.102
Patch103:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.103
Patch104:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.104
Patch105:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.105
Patch106:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.106
Patch107:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.107
Patch108:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.108
Patch109:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.109
Patch110:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.110
Patch111:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.111
Patch112:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.112
Patch113:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.113
Patch114:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.114
Patch115:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.115
Patch116:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.116
Patch117:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.117
Patch118:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.118
Patch119:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.119
Patch120:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.120
Patch121:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.121
Patch122:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.122
Patch123:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.123
Patch124:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.124
Patch125:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.125
Patch126:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.126
Patch127:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.127
Patch128:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.128
Patch129:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.129
Patch130:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.130
Patch131:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.131
Patch132:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.132
Patch133:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.133
Patch134:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.134
Patch135:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.135
Patch136:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.136
Patch137:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.137
Patch138:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.138
Patch139:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.139
Patch140:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.140
Patch141:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.141
Patch142:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.142
Patch143:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.143
Patch144:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.144
Patch145:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.145
Patch146:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.146
Patch147:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.147
Patch148:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.148
Patch149:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.149
Patch150:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.150
Patch151:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.151
Patch152:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.152
Patch153:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.153
Patch154:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.154
Patch155:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.155
Patch156:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.156
Patch157:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.157
Patch158:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.158
Patch159:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.159
Patch160:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.160
Patch161:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.161
Patch162:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.162
Patch163:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.163
Patch164:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.164
Patch165:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.165
Patch166:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.166
Patch167:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.167
Patch168:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.168
Patch169:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.169
Patch170:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.170
Patch171:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.171
Patch172:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.172
Patch173:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.173
Patch174:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.174
Patch175:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.175
Patch176:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.176
Patch177:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.177
Patch178:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.178
Patch179:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.179
Patch180:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.180
Patch181:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.181
Patch182:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.182
Patch183:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.183
Patch184:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.184
Patch185:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.185
Patch186:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.186
Patch187:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.187
Patch188:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.188
Patch189:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.189
Patch190:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.190
Patch191:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.191
Patch192:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.192
Patch193:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.193
Patch194:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.194
Patch195:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.195
Patch196:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.196
Patch197:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.197
Patch198:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.198
Patch199:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.199
Patch200:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.200
Patch201:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.201
Patch202:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.202
Patch203:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.203
Patch204:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.204
Patch205:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.205
Patch206:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.206
Patch207:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.207
Patch208:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.208
Patch209:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.209
Patch210:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.210
Patch211:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.211
Patch212:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.212
Patch213:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.213
Patch214:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.214
Patch215:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.215
Patch216:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.216
Patch217:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.217
Patch218:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.218
Patch219:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.219
Patch220:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.220
Patch221:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.221
Patch222:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.222
Patch223:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.223
Patch224:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.224
Patch225:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.225
Patch226:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.226
Patch227:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.227
Patch228:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.228
Patch229:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.229
Patch230:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.230
Patch231:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.231
Patch232:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.232
Patch233:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.233
Patch234:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.234
Patch235:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.235
Patch236:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.236
Patch237:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.237
Patch238:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.238
Patch239:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.239
Patch240:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.240
Patch241:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.241
Patch242:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.242
Patch243:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.243
Patch244:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.244
Patch245:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.245
Patch246:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.246
Patch247:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.247
Patch248:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.248
Patch249:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.249
Patch250:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.250
Patch251:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.251
Patch252:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.252
Patch253:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.253
Patch254:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.254
Patch255:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.255
Patch256:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.256
Patch257:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.257
Patch258:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.258
Patch259:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.259
Patch260:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.260
Patch261:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.261
Patch262:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.262
Patch263:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.263
Patch264:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.264
Patch265:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.265
Patch266:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.266
Patch267:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.267
Patch268:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.268
Patch269:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.269
Patch270:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.270
Patch271:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.271
Patch272:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.272
Patch273:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.273
Patch274:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.274
Patch275:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.275
Patch276:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.276
Patch277:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.277
Patch278:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.278
Patch279:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.279
Patch280:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.280
Patch281:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.281
Patch282:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.282
Patch283:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.283
Patch284:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.284
Patch285:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.285
Patch286:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.286
Patch287:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.287
Patch288:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.288
Patch289:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.289
Patch290:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.290
Patch291:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.291
Patch292:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.292
Patch293:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.293
Patch294:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.294
Patch295:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.295
Patch296:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.296
Patch297:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.297
Patch298:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.298
Patch299:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.299
Patch300:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.300
Patch301:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.301
Patch302:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.302
Patch303:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.303
Patch304:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.304
Patch305:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.305
Patch306:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.306
Patch307:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.307
Patch308:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.308
Patch309:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.309
Patch310:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.310
Patch311:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.311
Patch312:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.312
Patch313:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.313
Patch314:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.314
Patch315:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.315
Patch316:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.316
Patch317:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.317
Patch318:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.318
Patch319:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.319
Patch320:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.320
Patch321:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.321
Patch322:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.322
Patch323:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.323
Patch324:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.324
Patch325:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.325
Patch326:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.326
Patch327:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.327
Patch328:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.328
Patch329:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.329
Patch330:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.330
Patch331:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.331
Patch332:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.332
Patch333:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.333
Patch334:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.334
Patch335:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.335
Patch336:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.336
Patch337:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.337
Patch338:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.338
Patch339:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.339
Patch340:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.340
Patch341:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.341
Patch342:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.342
Patch343:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.343
Patch344:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.344
Patch345:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.345
Patch346:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.346
Patch347:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.347
Patch348:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.348
Patch349:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.349
Patch350:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.350
Patch351:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.351
Patch352:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.352
Patch353:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.353
Patch354:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.354
Patch355:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.355
Patch356:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.356
Patch357:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.357
Patch358:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.358
Patch359:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.359
Patch360:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.360
Patch361:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.361
Patch362:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.362
Patch363:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.363
Patch364:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.364
Patch365:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.365
Patch366:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.366
Patch367:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.367
Patch368:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.368
Patch369:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.369
Patch370:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.370
Patch371:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.371
Patch372:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.372
Patch373:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.373
Patch374:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.374
Patch375:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.375
Patch376:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.376
Patch377:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.377
Patch378:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.378
Patch379:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.379
Patch380:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.380
Patch381:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.381
Patch382:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.382
Patch383:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.383
Patch384:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.384
Patch385:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.385
Patch386:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.386
Patch387:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.387
Patch388:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.388
Patch389:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.389
Patch390:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.390
Patch391:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.391
Patch392:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.392
Patch393:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.393
Patch394:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.394
Patch395:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.395
Patch396:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.396
Patch397:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.397
Patch398:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.398
Patch399:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.399
Patch400:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.400
Patch401:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.401
Patch402:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.402
Patch403:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.403
Patch404:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.404
Patch405:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.405
Patch406:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.406
Patch407:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.407
Patch408:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.408
Patch409:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.409
Patch410:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.410
Patch411:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.411
Patch412:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.412
Patch413:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.413
Patch414:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.414
Patch415:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.415
Patch416:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.416
Patch417:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.417
Patch418:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.418
Patch419:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.419
Patch420:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.420
Patch421:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.421
Patch422:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.422
Patch423:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.423
Patch424:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.424
Patch425:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.425
Patch426:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.426
Patch427:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.427
Patch428:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.428
Patch429:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.429
Patch430:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.430
Patch431:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.431
Patch432:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.432
Patch433:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.433
Patch434:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.434
Patch435:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.435
Patch436:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.436
Patch437:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.437
Patch438:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.438
Patch439:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.439
Patch440:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.440
Patch441:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.441
Patch442:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.442
Patch443:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.443
Patch444:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.444
Patch445:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.445
Patch446:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.446
Patch447:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.447
Patch448:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.448
Patch449:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.449
Patch450:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.450
Patch451:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.451
Patch452:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.452
Patch453:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.453
Patch454:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.454
Patch455:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.455
Patch456:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.456
Patch457:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.457
Patch458:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.458
Patch459:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.459
Patch460:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.460
Patch461:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.461
Patch462:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.462
Patch463:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.463
Patch464:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.464
Patch465:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.465
Patch466:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.466
Patch467:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.467
Patch468:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.468
Patch469:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.469
Patch470:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.470
Patch471:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.471
Patch472:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.472
Patch473:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.473
Patch474:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.474
Patch475:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.475
Patch476:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.476
Patch477:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.477
Patch478:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.478
Patch479:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.479
Patch480:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.480
Patch481:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.481
Patch482:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.482
Patch483:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.483
Patch484:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.484
Patch485:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.485
Patch486:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.486
Patch487:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.487
Patch488:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.488
Patch489:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.489
Patch490:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.490
Patch491:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.491
Patch492:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.492
Patch493:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.493
Patch494:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.494
Patch495:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.495
Patch496:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.496
Patch497:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.497
Patch498:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.498
Patch499:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.499
Patch500:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.500
Patch501:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.501
Patch502:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.502
Patch503:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.503
Patch504:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.504
Patch505:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.505
Patch506:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.506
Patch507:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.507
Patch508:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.508
Patch509:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.509
Patch510:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.510
Patch511:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.511
Patch512:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.512
Patch513:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.513
Patch514:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.514
Patch515:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.515
Patch516:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.516
Patch517:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.517
Patch518:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.518
Patch519:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.519
Patch520:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.520
Patch521:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.521
Patch522:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.522
Patch523:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.523
Patch524:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.524
Patch525:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.525
Patch526:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.526
Patch527:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.527
Patch528:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.528
Patch529:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.529
Patch530:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.530
Patch531:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.531
Patch532:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.532

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130
PreReq:       OpenPKG, openpkg >= 20040130
%if "%{with_x11}" == "yes"
BuildPreReq:  X11, gtk
PreReq:       X11, gtk
%endif
%if "%{with_perl}" == "yes"
BuildPreReq:  perl
PreReq:       perl
%endif
%if "%{with_python}" == "yes"
BuildPreReq:  python
PreReq:       python
%endif
AutoReq:      no
AutoReqProv:  no

%description
    Vim (Vi Improved) is a text editor that is upwards compatible
    with the classical Unix Vi. It can be used to edit any ASCII
    text. It is especially useful for editing programs. Vim offers
    a lot of enhancements not available in the traditional Vi. For
    example, Vim has multi level undo, multi windows and buffers, syntax
    highlighting, command line editing, filename completion, on-line
    help, and visual selection.

%track
    prog vim:patchlevel = {
        version   = %{V_vl}.%{V_pl}
        url       = ftp://ftp.vim.org/pub/vim/patches/
        regex     = (\d+\.\d+\.\d+)
    }
    prog vim:rt1 = {
        version   = %{V_vl}
        url       = ftp://ftp.vim.org/pub/vim/unix/
        regex     = vim-(\d+.\d+)-rt1\.tar\.gz
    }
    prog vim:rt2 = {
        version   = %{V_vl}
        url       = ftp://ftp.vim.org/pub/vim/unix/
        regex     = vim-(\d+.\d+)-rt2\.tar\.gz
    }
    prog vim:src1 = {
        version   = %{V_vl}
        url       = ftp://ftp.vim.org/pub/vim/unix/
        regex     = vim-(\d+.\d+)-src1\.tar\.gz
    }
    prog vim:src2 = {
        version   = %{V_vl}
        url       = ftp://ftp.vim.org/pub/vim/unix/
        regex     = vim-(\d+.\d+)-src2\.tar\.gz
    }

%prep
    #   unpack base distribution parts
    %setup -q -c
    %setup -q -T -D -a 1
    %setup -q -T -D -a 2
    %setup -q -T -D -a 3
    %patch -p0

    #   apply initial jumbo patches
    #   %{l_gzip} -d -c $RPM_SOURCE_DIR/%{V_vl}.1-100.gz |\
    #       %{l_patch} -p0 -E -t -s >/dev/null 2>&1 || true

    #   apply remaining single patches
    i=1
    while [ $i -le %{V_pl} ]; do
        cat $RPM_SOURCE_DIR/%{V_vl}.`echo $i | awk '{ printf("%03d", $0); }'` |\
        %{l_patch} -p0 -E -t -s >/dev/null 2>&1 || true
        i=`expr $i + 1`
    done

    #   reorder the terminal library search to make sure our ncurses is
    #   not picked up too easily (because we do not want an explicit
    #   dependency to it because of vim:CORE vs. ncurses:BASE).
    %{l_shtool} subst \
        -e 's;ncurses termlib termcap curses;termlib termcap ncurses curses;' \
        vim%{V_vs}/src/auto/configure

    #   adjust introduction text for OpenPKG branding
    %{l_shtool} subst \
        -e 's;Modified by;Packaged by;' \
        vim%{V_vs}/src/version.c

%build
    #   configure package
    cd vim%{V_vs}/src
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    ./configure \
        --prefix=%{l_prefix} \
        --with-modified-by='%{l_openpkg_release}' \
%if "%{with_x11}" == "yes"
        --with-x \
        --x-includes=`%{l_prefix}/etc/rc --query x11_incdir` \
        --x-libraries=`%{l_prefix}/etc/rc --query x11_libdir` \
        --enable-gui=gtk \
        --with-gtk-prefix=%{l_prefix} \
        --disable-gtktest \
        --without-gnome \
%else
        --without-x \
        --disable-gui \
%endif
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
        --enable-perlinterp=%{l_prefix}/bin/perl \
%endif
%if "%{with_python}" == "yes"
        --enable-pythoninterp=%{l_prefix}/bin/python \
%endif
        --disable-nls
    %{l_shtool} subst \
        -e 's;^\(VIMRTDIR[^=]*=\).*;\1;' \
        Makefile

    #   build package
    %{l_make} %{l_mflags -O}

%install
    #   perform package installation procedure
    rm -rf $RPM_BUILD_ROOT
    ( cd vim%{V_vs}/src
      %{l_make} %{l_mflags} install \
          prefix=$RPM_BUILD_ROOT%{l_prefix}
    ) || exit $?

    #   strip down installation hierarchy
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/vim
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

    #   install run-command script
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE rc.vim} $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d/

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

