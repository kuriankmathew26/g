string=input("enter the string")
shift=int(input("shift value"))
enresult=""
deresult=""
a=10
while True:
    print("1.encryption\n2decryption,\n3.exit")
    ch=int(input("enter tyhe choice:"))
    if ch==1:
        al=ord('z')
        for s in string:
            if ord(s)==al:
                enresult=enresult+chr(ord('a')+(shift-1))
            else:
                enresult=enresult+chr(ord(s)+shift)
        print(enresult)
    elif ch==2:
        r=ord('a')
        for l in string:
            if ord(l)==r:
                deresult=deresult+chr(ord('z')-(shift-1))    
            else:
                deresult=deresult+chr(ord(l)-shift)
        print(deresult)
    elif ch==3:
        exit(0)

