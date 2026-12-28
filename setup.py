"""
Created By :- Cyber Army
Created On :- 25-2-2026
Youtube    :- https://youtube.com/@cyber_army_2.0
Github      :- https://github.com/cyber-army-20
Telegram   :- https://t.me/Cyber_Army_2_0
Contact    :- https://t.me/Cyber_Army_Chat_Bot
"""
"""
MIT License

Copyright (c) 2026 Cyber Army

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
"""
#------------------------------- module  -----------------------------------------#
import os,sys,time,shutil,subprocess, random,re
from os import popen
from importlib import import_module as eximport
import http.client
#------------------------------- clear  -----------------------------------------#
def clear():
    os.system("clear")
sys.stdout.write('\x1b]2; TERMUX Setup \x07')
#------------------------------- sprint  -----------------------------------------#
def sprint(s):
    for c in s + '\n' :
        sys.stdout.write(c)
        sys.stdout.flush()
        time.sleep(0.01)
#------------------------------- color  -----------------------------------------#
RED = '\033[1;31m'
WHITE = '\033[1;97m'
GREEN = '\033[1;32m' 
SAI="\033[1;30m"
YELLOW = '\033[1;33m'
BLUE = '\033[1;34m'
PURPLE = '\033[1;35m'
CRIM='\033[1;36m'
ORANGE= '\033[38;5;208m'
ORN='\033[38;5;214m'
LIGHT_RED     = "\033[91m"
LIGHT_GREEN   = "\033[92m"
LIGHT_YELLOW  = "\033[93m"
LIGHT_BLUE    = "\033[94m"
LIGHT_PURPLE  = "\033[95m"
LIGHT_CYAN    = "\033[96m"
LIGHT_WHITE   = "\033[97m"
ask  =     f"{YELLOW}[{GREEN}?{YELLOW}] {GREEN}"
success = f"{YELLOW}[{GREEN}√{YELLOW}] {GREEN}"
error  =    f"{YELLOW}[{RED}!{YELLOW}]{RED} Invalid Option !!!"
error2  =    f"{YELLOW}[{RED}!{YELLOW}] {RED}"
info  =   f"{YELLOW}[{GREEN}+{YELLOW}] {GREEN}"
info2  =   f"{YELLOW}[{GREEN}•{YELLOW}] {GREEN}"
cros=f"{YELLOW}[{RED}×{YELLOW}] {GREEN}"
my_color = [RED,WHITE,GREEN,SAI,YELLOW,BLUE,PURPLE,CRIM,ORANGE,ORN,LIGHT_RED,LIGHT_GREEN,LIGHT_YELLOW,LIGHT_BLUE,LIGHT_PURPLE,LIGHT_CYAN,LIGHT_WHITE]
#------------------------------- led -----------------------------------------#
def led():
    size = os.get_terminal_size()
    width = size.columns
    des=''
    for i in range(width):
        bi=random.choice(my_color)
        des+=f"{bi}-"
    print(des)
#------------------------------- variable -----------------------------------------#
pkgs=["php","openssh","curl","figlet","nmap","java","ruby","zip","unzip","wget","tor","python2","espeak","rust","tur-repo"]
modules=["bs4","faker","mechanize","httpx","requests","rich","Flask","fake_email","pyzipper","bcrypt","httplib2","pycurl","user_agent"]
version="1.3"
#------------------------------- logo1 -----------------------------------------#
def logoq():
    clear()
    aa=random.choice([46,82,118,124,154,160,190,196,202,208,214,220,226])
    logo1_1=f"\033[38;5;{aa+0}m     ╔═══╦═══╦═══╗╔═══╗"
    logo1_2=f"\033[38;5;{aa+1}m     ║╔═╗║╔═╗║╔═╗║║╔═╗║"
    logo1_3=f"\033[38;5;{aa+2}m     ║║─╚╣║─║╠╝╔╝║║║║║║"
    logo1_4=f"\033[38;5;{aa+3}m     ║║─╔╣╚═╝╠═╝╔╝║║║║║"
    logo1_5=f"\033[38;5;{aa+4}m     ║╚═╝║╔═╗║║╚═╦╣╚═╝║"
    logo1_6=f"\033[38;5;{aa+5}m     ╚═══╩╝─╚╩═══╩╩═══╝"
    width, _ = shutil.get_terminal_size()
    print(logo1_1.center(width));print(logo1_2.center(width));print(logo1_3.center(width));print(logo1_4.center(width));print(logo1_5.center(width));print(logo1_6.center(width))
#------------------------------- bgcommand -----------------------------------------#
def bg2(command, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, cwd="./"):
    try:
        return subprocess.Popen(command, shell=True, stdout=stdout, stderr=stderr, cwd=cwd)
    except Exception as e:
        pass
#------------------------------- clean len -----------------------------------------#
def clean_len(t):
    return len(re.sub(r'\x1b\[[0-9;]*m', '', t))
#------------------------------- box -----------------------------------------#
def box(text,start_colour="",end_colour="", version=""):
    size = os.get_terminal_size()
    width = size.columns
    top = f"{GREEN}╔" + "━" * (width-2) + "╗"
    bottom = "╚" + "━" * (width-2) + "╝"
    text_lines = text.split("\n")
    box_lines = [f"║{start_colour}{' ' * ((width - 2 - clean_len(line)) // 2)}{line}{' ' * (width - 2 - clean_len(line) - len(version) - ((width - 2 - clean_len(line)) // 2))}{version}{end_colour}{GREEN}║" for line in text_lines]
    return "\n".join([top] + box_lines + [bottom])
#------------------------------- Facebook page-----------------------------------------#
def Yt_Channel():
    os.system("xdg-open https://youtube.com/@cyber_army_2.0")
    time.sleep(2)
#------------------------------- logo -----------------------------------------#
logo =f""" {RED}██████  {GREEN}█████  {RED}███████     {GREEN}██████ 
{RED}██      {GREEN}██   ██      {RED}██    {GREEN}██    ██
{RED}██      {GREEN}███████ {RED}███████    {GREEN}██    ██
{RED}██      {GREEN}██   ██ {RED}██         {GREEN}██    ██
 {RED}██████ {GREEN}██   ██ {RED}███████ {CRIM}██  {GREEN}██████ """
def logo2(text="TERMUX SETUP"):
    clear()
    print(box(logo))
    print(box(text,"\33[0;41m","\033[0;92m", version ))
#------------------------------- main -----------------------------------------#
def main():
    logo2()
    if check_internet_http():
        pass
    else:sys.exit(f"{error2}Please Check Your Internet Connection.")
    logo2()
    print(f"{YELLOW}[{GREEN}01{YELLOW}] {GREEN}Start Setup")
    print(f"{YELLOW}[{GREEN}02{YELLOW}] {GREEN}Show Pkgs & Modules")
    print(f"{YELLOW}[{GREEN}TG{YELLOW}] {GREEN}Telegram Channel")
    print(f"{YELLOW}[{GREEN}YT{YELLOW}] {GREEN}YouTube Channel")
    print(f"{YELLOW}[{GREEN}CO{YELLOW}] {GREEN}Contact")
    print(f"{YELLOW}[{RED}00{YELLOW}] {RED}Exit")
    led()
    inp=input(f"{info}{BLUE}Enter Your Choice :-{GREEN} ")
    if inp in ["1","01","a","A"]:
        setup1()
    elif inp in ["2","02","b","B"]:
        show()
        input(f"{info}{BLUE}Enter To Back :- ")
        main()
    elif inp in ["YT","Yt","yT","yt","Y","y"]:
        Yt_Channel();main()
    elif inp in ["TG","Tg","tG","tg","T","t"]:
        os.system("xdg-open https://t.me/Cyber_Army_2_0");main()
    elif inp in ["CO","Co","cO","co","c","C"]:
        os.system("xdg-open https://t.me/Cyber_Army_Chat_Bot");main()
    elif inp in ["0","00","exit","Exit","EXIT"]:
        sys.exit()
    else:sprint(error);time.sleep(1);main()
#------------------------------- check internet -----------------------------------------#
def check_internet_http():
    connection = http.client.HTTPConnection("www.google.com", timeout=3)
    try:
        connection.request("HEAD", "/")
        connection.close()
        return True
    except Exception:
        connection.close()
        return False

#------------------------------- check module -----------------------------------------#
def bg_install(pkg_n, pkg_or_modul):
    if pkg_or_modul == "pkg":
        cmd = f"pkg install {pkg_n} -y"
    else:
        cmd = f"pip install {pkg_n}"
    proc = bg2(cmd)
    spinner = ["⠋", "⠙", "⠹", "⠸", "⠼", "⠴", "⠦", "⠧", "⠇", "⠏"]
    i = 0
    while proc.poll() is None:
        frame = spinner[i % len(spinner)]
        text = f"{GREEN}Installing {pkg_n} {frame}"
        sys.stdout.write("\r" + text + " " * 5)
        sys.stdout.flush()
        time.sleep(0.1)
        i += 1
    sys.stdout.write("\r" + " " * (len(pkg_n) + 20) + "\r")
    sys.stdout.flush()
    if proc.returncode == 0:
        print(f"{success}{pkg_n.capitalize()} Install Successful.")
        return True
    else:
        print(f"{cros}{RED}{pkg_n.capitalize()} Install Failed.")
        return False

#------------------------------- install PKG bg -----------------------------------------#
def install_pkg_bg():
    print(f"{info2}Installing PKGs")
    for pkg in pkgs:
        bg_install(pkg,"pkg")
    print(f"{success}All Pkg Install Successful")
    led()
#------------------------------- install module bg -----------------------------------------#
def install_module_bg():
    print(f"{info2}Installing Modules")
    for module in modules:
        bg_install(module,"module")
    print(f"{success}All Module Install Successful")
    led()
#------------------------------- setup2 -----------------------------------------#
def setup1():
    logo2()
    print (f'{info}Allow the Button For Access the Storage in Termux')
    os.system("termux-setup-storage")
    os.system("termux-setup-storage -y")
    os.system("pkg update -y")
    os.system('pkg upgrade -y')
    logo2()
    install_pkg_bg()
    install_module_bg()
    led()
    print(f"{success}All Setup Successful.")

#------------------------------- install module -----------------------------------------#
def show():
    logo2()
    sprint(f"{info2}{ORANGE}Showing PKGs")
    sprint(f"{YELLOW}[{CRIM}01{YELLOW}] {GREEN}pkg update -y")
    sprint(f"{YELLOW}[{CRIM}02{YELLOW}] {GREEN}pkg upgrade -y")
    for i,pkg in enumerate(pkgs, start=3):
        sprint(f"{YELLOW}[{CRIM}{i:02}{YELLOW}] {GREEN}pkg install {pkg} -y")
    led()
    sprint(f"{info2}{ORANGE}Showing Modules")
    for m,module in enumerate(modules, start=1):
        sprint(f"{YELLOW}[{CRIM}{m:02}{YELLOW}] {GREEN}pip install {module}")
    led()
#------------------------------- last  -----------------------------------------#
if (__name__ == "__main__"):
    Yt_Channel()
    time.sleep(2)
    main()


