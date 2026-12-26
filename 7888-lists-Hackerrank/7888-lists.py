if __name__ == '__main__':
    mylist = []
    N = int(input())
    for i in range(N):
        cmd = input().split()
        cmdlist = list(cmd)
        if cmdlist[0] == "insert":
            mylist.insert(int(cmdlist[1]),int(cmdlist[2]))
        elif cmdlist[0] == "print":
            print(mylist)
        elif cmdlist[0] == "remove":
            mylist.remove(int(cmdlist[1]))
        elif cmdlist[0] == "append":
            mylist.append(int(cmdlist[1]))
        elif cmdlist[0] == "sort":
            mylist.sort()
        elif cmdlist[0] == "pop":
            mylist.pop()
        elif cmdlist[0] == "reverse":
            mylist.reverse()
            
    


# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna