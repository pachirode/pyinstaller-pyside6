# Resource object code (Python 3)
# Created by: object code
# Created by: The Resource Compiler for Qt version 6.10.1
# WARNING! All changes made in this file will be lost!

from PySide6 import QtCore

qt_resource_data = b"\
\x00\x003\xcb\
#\
 Original code C\
opyright (C) 202\
2 muziing\x0d\x0a# Mod\
ifications Copyr\
ight (C) 2026 pa\
chirode\x0d\x0a#\x0d\x0a# Li\
censed under the\
 GPLv3 License: \
https://www.gnu.\
org/licenses/gpl\
-3.0.html\x0d\x0a#\x0d\x0a# \
For details: htt\
ps://github.com/\
muziing/Py2exe-G\
UI/blob/main/REA\
DME.md#license\x0d\x0a\
\x0d\x0aoptions:\x0d\x0a\x0d\x0a  \
# Options\x0d\x0a  - o\
ption: \x22-h, --he\
lp\x22\x0d\x0a    descrip\
tion: \x22show this\
 help message an\
d exit\x22\x0d\x0a    pla\
tform: [ all ]\x0d\x0a\
\x0d\x0a  - option: \x22-\
v, --version\x22\x0d\x0a \
   description: \
\x22Show program ve\
rsion info and e\
xit.\x22\x0d\x0a    platf\
orm: [ all ]\x0d\x0a\x0d\x0a\
  - option: \x22--d\
istpath DIR\x22\x0d\x0a  \
  description: \x22\
Where to put the\
 bundled app (de\
fault: ./dist)\x22\x0d\
\x0a    platform: [\
 all ]\x0d\x0a\x0d\x0a  - op\
tion: \x22--workpat\
h WORKPATH\x22\x0d\x0a   \
 description: \x22W\
here to put all \
the temporary wo\
rk files, .log, \
.pyz and etc. (d\
efault: ./build)\
\x22\x0d\x0a    platform:\
 [ all ]\x0d\x0a\x0d\x0a  - \
option: \x22-y, --n\
oconfirm\x22\x0d\x0a    d\
escription: \x22Rep\
lace output dire\
ctory (default: \
SPECPATH/dist/SP\
ECNAME) without \
asking for confi\
rmation\x22\x0d\x0a    pl\
atform: [ all ]\x0d\
\x0a\x0d\x0a  - option: \x22\
--upx-dir UPX_DI\
R\x22\x0d\x0a    descript\
ion: \x22Path to UP\
X utility (defau\
lt: search the e\
xecution path)\x22\x0d\
\x0a    platform: [\
 all ]\x0d\x0a\x0d\x0a  - op\
tion: \x22--clean\x22\x0d\
\x0a    description\
: \x22Clean PyInsta\
ller cache and r\
emove temporary \
files before bui\
lding.\x22\x0d\x0a    pla\
tform: [ all ]\x0d\x0a\
\x0d\x0a  - option: \x22-\
-log-level LEVEL\
\x22\x0d\x0a    descripti\
on: \x22Amount of d\
etail in build-t\
ime console mess\
ages. LEVEL may \
be one of TRACE,\
 DEBUG, INFO, WA\
RN, DEPRECATION,\
 ERROR, FATAL (d\
efault: INFO). A\
lso settable via\
 and overrides t\
he PYI_LOG_LEVEL\
 environment var\
iable.\x22\x0d\x0a    pla\
tform: [ all ]\x0d\x0a\
\x0d\x0a\x0d\x0a  # What To \
Generate\x0d\x0a  - op\
tion: \x22-D, --one\
dir\x22\x0d\x0a    descri\
ption: \x22Create a\
 one-folder bund\
le containing an\
 executable (def\
ault)\x22\x0d\x0a    plat\
form: [ all ]\x0d\x0a\x0d\
\x0a  - option: \x22-F\
, --onefile\x22\x0d\x0a  \
  description: \x22\
Create a one-fil\
e bundled execut\
able.\x22\x0d\x0a    plat\
form: [ all ]\x0d\x0a\x0d\
\x0a  - option: \x22--\
specpath DIR\x22\x0d\x0a \
   description: \
\x22Folder to store\
 the generated s\
pec file (defaul\
t: current direc\
tory)\x22\x0d\x0a    plat\
form: [ all ]\x0d\x0a\x0d\
\x0a  - option: \x22-n\
 NAME, --name NA\
ME\x22\x0d\x0a    descrip\
tion: \x22Name to a\
ssign to the bun\
dled app and spe\
c file (default:\
 first script\xe2\x80\x99\
s basename)\x22\x0d\x0a  \
  platform: [ al\
l ]\x0d\x0a\x0d\x0a  - optio\
n: \x22--contents-d\
irectory CONTENT\
S_DIRECTORY\x22\x0d\x0a  \
  description: \x22\
For onedir build\
s only, specify \
the name of the \
directory in whi\
ch all supportin\
g files (i.e. ev\
erything except \
the executable i\
tself) will be p\
laced in. Use \xe2\x80\
\x9c.\xe2\x80\x9d to re-enab\
le old onedir la\
yout without con\
tents directory.\
\x22\x0d\x0a    platform:\
 [ all ]\x0d\x0a\x0d\x0a\x0d\x0a  \
# What To Bundle\
, Where To Searc\
h\x0d\x0a  - option: \x22\
--add-data SOURC\
E:DEST\x22\x0d\x0a    des\
cription: \x22Addit\
ional data files\
 or directories \
containing data \
files to be adde\
d to the applica\
tion. The argume\
nt value should \
be in form of \xe2\x80\
\x9csource:dest_dir\
\xe2\x80\x9d, where sourc\
e is the path to\
 file (or direct\
ory) to be colle\
cted, dest_dir i\
s the destinatio\
n directory rela\
tive to the top-\
level applicatio\
n directory, and\
 both paths are \
separated by a c\
olon (:). To put\
 a file in the t\
op-level applica\
tion directory, \
use . as a dest_\
dir. This option\
 can be used mul\
tiple times.\x22\x0d\x0a \
   platform: [ a\
ll ]\x0d\x0a\x0d\x0a  - opti\
on: \x22--add-binar\
y SOURCE:DEST\x22\x0d\x0a\
    description:\
 \x22Additional bin\
ary files to be \
added to the exe\
cutable. See the\
 --add-data opti\
on for the forma\
t. This option c\
an be used multi\
ple times.\x22\x0d\x0a   \
 platform: [ all\
 ]\x0d\x0a\x0d\x0a  - option\
: \x22-p DIR, --pat\
hs DIR\x22\x0d\x0a    des\
cription: \x22A pat\
h to search for \
imports (like us\
ing PYTHONPATH).\
 Multiple paths \
are allowed, sep\
arated by ':', o\
r use this optio\
n multiple times\
. Equivalent to \
supplying the pa\
thex argument in\
 the spec file.\x22\
\x0d\x0a    platform: \
[ all ]\x0d\x0a\x0d\x0a  - o\
ption: \x22--hidden\
-import MODULENA\
ME, --hiddenimpo\
rt MODULENAME\x22\x0d\x0a\
    description:\
 \x22Name an import\
 not visible in \
the code of the \
script(s). This \
option can be us\
ed multiple time\
s.\x22\x0d\x0a    platfor\
m: [ all ]\x0d\x0a\x0d\x0a  \
- option: \x22--col\
lect-submodules \
MODULENAME\x22\x0d\x0a   \
 description: \x22C\
ollect all submo\
dules from the s\
pecified package\
 or module. This\
 option can be u\
sed multiple tim\
es.\x22\x0d\x0a    platfo\
rm: [ all ]\x0d\x0a\x0d\x0a \
 - option: \x22--co\
llect-data MODUL\
ENAME, --collect\
-datas MODULENAM\
E\x22\x0d\x0a    descript\
ion: \x22Collect al\
l data from the \
specified packag\
e or module. Thi\
s option can be \
used multiple ti\
mes.\x22\x0d\x0a    platf\
orm: [ all ]\x0d\x0a\x0d\x0a\
  - option: \x22--c\
ollect-binaries \
MODULENAME\x22\x0d\x0a   \
 description: \x22C\
ollect all binar\
ies from the spe\
cified package o\
r module. This o\
ption can be use\
d multiple times\
.\x22\x0d\x0a    platform\
: [ all ]\x0d\x0a\x0d\x0a  -\
 option: \x22--coll\
ect-all MODULENA\
ME\x22\x0d\x0a    descrip\
tion: \x22Collect a\
ll submodules, d\
ata files, and b\
inaries from the\
 specified packa\
ge or module. Th\
is option can be\
 used multiple t\
imes.\x22\x0d\x0a    plat\
form: [ all ]\x0d\x0a\x0d\
\x0a  - option: \x22--\
copy-metadata PA\
CKAGENAME\x22\x0d\x0a    \
description: \x22Co\
py metadata for \
the specified pa\
ckage. This opti\
on can be used m\
ultiple times.\x22\x0d\
\x0a    platform: [\
 all ]\x0d\x0a\x0d\x0a  - op\
tion: \x22--recursi\
ve-copy-metadata\
 PACKAGENAME\x22\x0d\x0a \
   description: \
\x22Copy metadata f\
or the specified\
 package and all\
 its dependencie\
s. This option c\
an be used multi\
ple times.\x22\x0d\x0a   \
 platform: [ all\
 ]\x0d\x0a\x0d\x0a  - option\
: \x22--additional-\
hooks-dir HOOKSP\
ATH\x22\x0d\x0a    descri\
ption: \x22An addit\
ional path to se\
arch for hooks. \
This option can \
be used multiple\
 times.\x22\x0d\x0a    pl\
atform: [ all ]\x0d\
\x0a\x0d\x0a  - option: \x22\
--runtime-hook R\
UNTIME_HOOKS\x22\x0d\x0a \
   description: \
\x22Path to a custo\
m runtime hook f\
ile. A runtime h\
ook is code that\
 is bundled with\
 the executable \
and is executed \
before any other\
 code or module \
to set up specia\
l features of th\
e runtime enviro\
nment. This opti\
on can be used m\
ultiple times.\x22\x0d\
\x0a    platform: [\
 all ]\x0d\x0a\x0d\x0a  - op\
tion: \x22--exclude\
-module EXCLUDES\
\x22\x0d\x0a    descripti\
on: \x22Optional mo\
dule or package \
(the Python name\
, not the path n\
ame) that will b\
e ignored (as th\
ough it was not \
found). This opt\
ion can be used \
multiple times.\x22\
\x0d\x0a    platform: \
[ all ]\x0d\x0a\x0d\x0a  - o\
ption: \x22--splash\
 IMAGE_FILE\x22\x0d\x0a  \
  description: \x22\
(EXPERIMENTAL) A\
dd an splash scr\
een with the ima\
ge IMAGE_FILE to\
 the application\
. The splash scr\
een can display \
progress updates\
 while unpacking\
.\x22\x0d\x0a    platform\
: [ all ]\x0d\x0a\x0d\x0a\x0d\x0a \
 # How To Genera\
te\x0d\x0a  - option: \
\x22-d {all,imports\
,bootloader,noar\
chive}, --debug \
{all,imports,boo\
tloader,noarchiv\
e}\x22\x0d\x0a    descrip\
tion: \x22Provide a\
ssistance with d\
ebugging a froze\
n application. T\
his argument may\
 be provided mul\
tiple times to s\
elect several of\
 the following o\
ptions. - all: A\
ll three of the \
following option\
s. - imports: sp\
ecify the -v opt\
ion to the under\
lying Python int\
erpreter, causin\
g it to print a \
message each tim\
e a module is in\
itialized, showi\
ng the place (fi\
lename or built-\
in module) from \
which it is load\
ed. See https://\
docs.python.org/\
3/using/cmdline.\
html#id4. - boot\
loader: tell the\
 bootloader to i\
ssue progress me\
ssages while ini\
tializing and st\
arting the bundl\
ed app. Used to \
diagnose problem\
s with missing i\
mports. - noarch\
ive: instead of \
storing all froz\
en Python source\
 files as an arc\
hive inside the \
resulting execut\
able, store them\
 as files in the\
 resulting outpu\
t directory.\x22\x0d\x0a \
   platform: [ a\
ll ]\x0d\x0a\x0d\x0a  - opti\
on: \x22--python-op\
tion PYTHON_OPTI\
ON\x22\x0d\x0a    descrip\
tion: \x22Specify a\
 command-line op\
tion to pass to \
the Python inter\
preter at runtim\
e. Currently sup\
ports \xe2\x80\x9cv\xe2\x80\x9d (e\
quivalent to \xe2\x80\x9c\
\xe2\x80\x93debug imports\
\xe2\x80\x9d), \xe2\x80\x9cu\xe2\x80\x9d, \xe2\
\x80\x9cW <warning con\
trol>\xe2\x80\x9d, \xe2\x80\x9cX <\
xoption>\xe2\x80\x9d, and\
 \xe2\x80\x9chash_seed=<v\
alue>\xe2\x80\x9d. For de\
tails, see the s\
ection \xe2\x80\x9cSpecif\
ying Python Inte\
rpreter Options\xe2\
\x80\x9d in PyInstalle\
r manual.\x22\x0d\x0a    \
platform: [ all \
]\x0d\x0a\x0d\x0a  - option:\
 \x22-s, --strip\x22\x0d\x0a\
    description:\
 \x22Apply a symbol\
-table strip to \
the executable a\
nd shared libs (\
not recommended \
for Windows)\x22\x0d\x0a \
   platform: [ a\
ll ]\x0d\x0a\x0d\x0a  - opti\
on: \x22--noupx\x22\x0d\x0a \
   description: \
\x22Do not use UPX \
even if it is av\
ailable (works d\
ifferently betwe\
en Windows and *\
nix)\x22\x0d\x0a    platf\
orm: [ all ]\x0d\x0a\x0d\x0a\
  - option: \x22--u\
px-exclude FILE\x22\
\x0d\x0a    descriptio\
n: \x22Prevent a bi\
nary from being \
compressed when \
using upx. This \
is typically use\
d if upx corrupt\
s certain binari\
es during compre\
ssion. FILE is t\
he filename of t\
he binary withou\
t path. This opt\
ion can be used \
multiple times.\x22\
\x0d\x0a    platform: \
[ all ]\x0d\x0a\x0d\x0a\x0d\x0a  #\
 Windows And Mac\
 Os X Specific O\
ptions\x0d\x0a  - opti\
on: \x22-c, --conso\
le, --nowindowed\
\x22\x0d\x0a    descripti\
on: \x22Open a cons\
ole window for s\
tandard i/o (def\
ault). On Window\
s this option ha\
s no effect if t\
he first script \
is a \xe2\x80\x98.pyw\xe2\x80\x99 \
file.\x22\x0d\x0a    plat\
form: [ Windows,\
 macOS ]\x0d\x0a\x0d\x0a  - \
option: \x22-w, --w\
indowed, --nocon\
sole\x22\x0d\x0a    descr\
iption: \x22Windows\
 and Mac OS X: d\
o not provide a \
console window f\
or standard i/o.\
 On Mac OS this \
also triggers bu\
ilding a Mac OS \
.app bundle. On \
Windows this opt\
ion is automatic\
ally set if the \
first script is \
a \xe2\x80\x98.pyw\xe2\x80\x99 fil\
e. This option i\
s ignored on *NI\
X systems.\x22\x0d\x0a   \
 platform: [ Win\
dows, macOS ]\x0d\x0a\x0d\
\x0a  - option: \x22-i\
 <FILE.ico or FI\
LE.exe,ID or FIL\
E.icns or Image \
or \x5c\x22NONE\x5c\x22>, --\
icon <FILE.ico o\
r FILE.exe,ID or\
 FILE.icns or Im\
age or \x5c\x22NONE\x5c\x22>\
\x22\x0d\x0a    descripti\
on: \x22FILE.ico: a\
pply the icon to\
 a Windows execu\
table. FILE.exe,\
ID: extract the \
icon with ID fro\
m an exe. FILE.i\
cns: apply the i\
con to the .app \
bundle on Mac OS\
. If an image fi\
le is entered th\
at isn\xe2\x80\x99t in th\
e platform forma\
t (ico on Window\
s, icns on Mac),\
 PyInstaller tri\
es to use Pillow\
 to translate th\
e icon into the \
correct format (\
if Pillow is ins\
talled). Use \xe2\x80\x9c\
NONE\xe2\x80\x9d to not a\
pply any icon, t\
hereby making th\
e OS show some d\
efault (default:\
 apply PyInstall\
er\xe2\x80\x99s icon). Th\
is option can be\
 used multiple t\
imes.\x22\x0d\x0a    plat\
form: [ Windows,\
 macOS ]\x0d\x0a\x0d\x0a  - \
option: \x22--disab\
le-windowed-trac\
eback\x22\x0d\x0a    desc\
ription: \x22Disabl\
e traceback dump\
 of unhandled ex\
ception in windo\
wed (noconsole) \
mode (Windows an\
d macOS only), a\
nd instead displ\
ay a message tha\
t this feature i\
s disabled.\x22\x0d\x0a  \
  platform: [ Wi\
ndows, macOS ]\x0d\x0a\
\x0d\x0a\x0d\x0a  # Windows \
Specific Options\
\x0d\x0a  - option: \x22-\
-version-file FI\
LE\x22\x0d\x0a    descrip\
tion: \x22Add a ver\
sion resource fr\
om FILE to the e\
xe.\x22\x0d\x0a    platfo\
rm: [ Windows ]\x0d\
\x0a\x0d\x0a  - option: \x22\
-m <FILE or XML>\
, --manifest <FI\
LE or XML>\x22\x0d\x0a   \
 description: \x22A\
dd manifest FILE\
 or XML to the e\
xe.\x22\x0d\x0a    platfo\
rm: [ Windows ]\x0d\
\x0a\x0d\x0a  - option: \x22\
-r RESOURCE, --r\
esource RESOURCE\
\x22\x0d\x0a    descripti\
on: \x22Add or upda\
te a resource to\
 a Windows execu\
table. The RESOU\
RCE is one to fo\
ur items, FILE[,\
TYPE[,NAME[,LANG\
UAGE]]]. FILE ca\
n be a data file\
 or an exe/dll. \
For data files, \
at least TYPE an\
d NAME must be s\
pecified. LANGUA\
GE defaults to 0\
 or may be speci\
fied as wildcard\
 * to update all\
 resources of th\
e given TYPE and\
 NAME. For exe/d\
ll files, all re\
sources from FIL\
E will be added/\
updated to the f\
inal executable \
if TYPE, NAME an\
d LANGUAGE are o\
mitted or specif\
ied as wildcard \
*. This option c\
an be used multi\
ple times.\x22\x0d\x0a   \
 platform: [ Win\
dows ]\x0d\x0a\x0d\x0a  - op\
tion: \x22--uac-adm\
in\x22\x0d\x0a    descrip\
tion: \x22Using thi\
s option creates\
 a Manifest that\
 will request el\
evation upon app\
lication start.\x22\
\x0d\x0a    platform: \
[ Windows ]\x0d\x0a\x0d\x0a \
 - option: \x22--ua\
c-uiaccess\x22\x0d\x0a   \
 description: \x22U\
sing this option\
 allows an eleva\
ted application \
to work with Rem\
ote Desktop.\x22\x0d\x0a \
   platform: [ W\
indows ]\x0d\x0a\x0d\x0a  - \
option: \x22--hide-\
console {hide-la\
te,minimize-late\
,hide-early,mini\
mize-early}\x22\x0d\x0a  \
  description: \x22\
Windows only: in\
 console-enabled\
 executable, hav\
e bootloader aut\
omatically hide \
or minimize the \
console window i\
f the program ow\
ns the console w\
indow (i.e., was\
 not launched fr\
om an existing c\
onsole window).\x22\
\x0d\x0a    platform: \
[ Windows ]\x0d\x0a\x0d\x0a\x0d\
\x0a  # MacOS Speci\
fic Options\x0d\x0a  -\
 option: \x22--argv\
-emulation\x22\x0d\x0a   \
 description: \x22E\
nable argv emula\
tion for macOS a\
pp bundles. If e\
nabled, the init\
ial open documen\
t/URL event is p\
rocessed by the \
bootloader and t\
he passed file p\
aths or URLs are\
 appended to sys\
.argv.\x22\x0d\x0a    pla\
tform: [ macOS ]\
\x0d\x0a\x0d\x0a  - option: \
\x22--osx-bundle-id\
entifier BUNDLE_\
IDENTIFIER\x22\x0d\x0a   \
 description: \x22M\
ac OS .app bundl\
e identifier is \
used as the defa\
ult unique progr\
am name for code\
 signing purpose\
s. The usual for\
m is a hierarchi\
cal name in reve\
rse DNS notation\
. For example: c\
om.mycompany.dep\
artment.appname \
(default: first \
script\xe2\x80\x99s basen\
ame)\x22\x0d\x0a    platf\
orm: [ macOS ]\x0d\x0a\
\x0d\x0a  - option: \x22-\
-target-architec\
ture ARCH, --tar\
get-arch ARCH\x22\x0d\x0a\
    description:\
 \x22Target archite\
cture (macOS onl\
y; valid values:\
 x86_64, arm64, \
universal2). Ena\
bles switching b\
etween universal\
2 and single-arc\
h version of fro\
zen application \
(provided python\
 installation su\
pports the targe\
t architecture).\
 If not target a\
rchitecture is n\
ot specified, th\
e current runnin\
g architecture i\
s targeted.\x22\x0d\x0a  \
  platform: [ ma\
cOS ]\x0d\x0a\x0d\x0a  - opt\
ion: \x22--codesign\
-identity IDENTI\
TY\x22\x0d\x0a    descrip\
tion: \x22Code sign\
ing identity (ma\
cOS only). Use t\
he provided iden\
tity to sign col\
lected binaries \
and generated ex\
ecutable. If sig\
ning identity is\
 not provided, a\
d- hoc signing i\
s performed inst\
ead.\x22\x0d\x0a    platf\
orm: [ macOS ]\x0d\x0a\
\x0d\x0a  - option: \x22-\
-osx-entitlement\
s-file FILENAME\x22\
\x0d\x0a    descriptio\
n: \x22Entitlements\
 file to use whe\
n code-signing t\
he collected bin\
aries (macOS onl\
y).\x22\x0d\x0a    platfo\
rm: [ macOS ]\x0d\x0a\x0d\
\x0a\x0d\x0a  # Rarely Us\
ed Special Optio\
ns\x0d\x0a  - option: \
\x22--runtime-tmpdi\
r PATH\x22\x0d\x0a    des\
cription: \x22Where\
 to extract libr\
aries and suppor\
t files in onefi\
le-mode. If this\
 option is given\
, the bootloader\
 will ignore any\
 temp-folder loc\
ation defined by\
 the run-time OS\
. The _MEIxxxxxx\
-folder will be \
created here. Pl\
ease use this op\
tion only if you\
 know what you a\
re doing.\x22\x0d\x0a    \
platform: [ all \
]\x0d\x0a\x0d\x0a  - option:\
 \x22--bootloader-i\
gnore-signals\x22\x0d\x0a\
    description:\
 \x22Tell the bootl\
oader to ignore \
signals rather t\
han forwarding t\
hem to the child\
 process. Useful\
 in situations w\
here for example\
 a supervisor pr\
ocess signals bo\
th the bootloade\
r and the child \
(e.g., via a pro\
cess group) to a\
void signalling \
the child twice.\
\x22\x0d\x0a    platform:\
 [ all ]\x0d\x0a\
"

qt_resource_name = b"\
\x00\x07\
\x0ad\xcfc\
\x00C\
\x00o\x00n\x00f\x00i\x00g\x00s\
\x00\x12\
\x0e\xa4\x02w\
\x00p\
\x00y\x00i\x00n\x00s\x00t\x00a\x00l\x00l\x00e\x00r\x00_\x00c\x00o\x00n\x00f\x00i\
\x00g\
"

qt_resource_struct = b"\
\x00\x00\x00\x00\x00\x02\x00\x00\x00\x01\x00\x00\x00\x01\
\x00\x00\x00\x00\x00\x00\x00\x00\
\x00\x00\x00\x00\x00\x02\x00\x00\x00\x01\x00\x00\x00\x02\
\x00\x00\x00\x00\x00\x00\x00\x00\
\x00\x00\x00\x14\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\
\x00\x00\x01\x9c\x09\x03H}\
"

def qInitResources():
    QtCore.qRegisterResourceData(0x03, qt_resource_struct, qt_resource_name, qt_resource_data)

def qCleanupResources():
    QtCore.qUnregisterResourceData(0x03, qt_resource_struct, qt_resource_name, qt_resource_data)

qInitResources()
