def factor(No1):
    for i in range(1, No1 + 1):
        if No1 %i==0:
            print(i)

def main():
    A=12
    factor(A)

if __name__=="__main__":
    main()