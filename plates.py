
def main():
    plate = input("Enter a vanity plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")

def is_valid(s):
    if len(s) < 2 or len(s) > 6:
        return False
    if not s[0].isalpha() or not s[1:].isalnum():
        return False
    if '0' in s and s[s.index('0') - 1].isdigit():
        return False
    if s[-1].isdigit() and s[-1] == '0':
        return False
    return True

if __name__ == "__main__":
    main()