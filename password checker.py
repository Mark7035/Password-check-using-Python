from colorama import Fore,Style, init
init(autoreset=True, strip=False)
specials="?!@£$%*&~_-+=}{]["
bold_red=Style.BRIGHT+Fore.RED
reset=Style.RESET_ALL
pw=input("enter a password")
length=len(pw)
has_lower = False
has_upper = False
has_digit = False
has_specials = False
for ch in pw:
    if ch.islower():
        has_lower = True
    if ch.isupper():
        has_upper = True
    if ch.isdigit():
        has_digit = True
    if ch in specials:
        has_specials = True
if length>=8:
    print(Fore.GREEN+"Length OK")
else:
    print(bold_red+"Password must be 8 or more characters "+reset)
if has_lower:
    print(Fore.GREEN+"Has lowercase")
else:
    print(bold_red,"Password must contain lowercase"+reset)
if has_upper:
    print(Fore.GREEN+"Has uppercase")
else:
    print(bold_red+"Password must contain uppercase"+reset)
if has_digit:
    print(Fore.GREEN+"Has digit(s)")
else:
    print(bold_red+"Passsword must contain digit\digits"+reset)
if has_specials:
    print(Fore.GREEN+"Has special characters")
else:
    print(bold_red+"Doesnt have special charaters"+reset)