def words(vowel):
    if vowel in "aeiouAEIOU":
        print("word is vowel")
    else:
        print("word is not vowel")

def main():
    A=input("enter the words:")
    words(A)

if __name__=="__main__":
    main()