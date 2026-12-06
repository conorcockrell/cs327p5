import re

class CockrecaWood5jaRegEx():
    def testRegEx():
        # local and domain regex
        local = r"(([a-z0-9!#$%&*+\-/=?^_`{|}~]+(\.[a-z0-9!#$%&*+\-/=?^_`{|}~]+)*)|(\"[a-z0-9!#$%&*+\-/=?^_`{|}~\.]+\"))"
        # explanation of local
        # the local starts with at least one character not including a "." because it can't start with that
        # then after theres a parenthesis making a group in which there can be 0 or more of whats inside
        # whats inside is a "." with the \ to denote an acutal period and any amount of characters after it
        # which makes it so that the local part cannot end in a dot as well
        # for the quote rules there is a seperate rule at the end which | (ors) the entire first part of the expression
        # with the second half which basically says you can abide by the first halfs rules or if it is between quotes
        # there can be any amount of characters as well as any amount of "."s
        domain = ""
        myregex = f"{local}@{domain}"
        pattern = re.compile(myregex, re.IGNORECASE)

        with open ("clinton-33727-emails-by-wiki-03.txt", "r") as file:
            for line in file:
                for message in pattern.finditer(line):
                    emailName = message.group(0)
                    print(emailName)


def main():
    CockrecaWood5jaRegEx.testRegEx()

if __name__ == "__main__":
    main()
