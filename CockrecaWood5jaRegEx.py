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
        domain = r"(([a-z0-9]([a-z0-9\-]*[a-z0-9])?)((\.[a-z0-9]([a-z0-9-]*[a-z0-9])?))*|(\[[0-9]{1,3}(\.[0-9]{1,3}){3}\]))"
        myregex = f"{local}@{domain}"
        pattern = re.compile(myregex, re.IGNORECASE)

        with open ("clinton-33727-emails-by-wiki-03.txt", "r") as file:
            for line in file:
                for message in pattern.finditer(line):
                    emailName = message.group(0)
                    print(emailName)


def main():
    # CockrecaWood5jaRegEx.testRegEx()
    print("****** Project 5 Output ******")
    local = r"(([a-z0-9!#$%&*+\-/=?^_`{|}~]+(\.[a-z0-9!#$%&*+\-/=?^_`{|}~]+)*)|(\"[a-z0-9!#$%&*+\-/=?^_`{|}~\.]+\"))"
    domain = r"(([a-z0-9]([a-z0-9\-]*[a-z0-9])?)((\.[a-z0-9]([a-z0-9-]*[a-z0-9])?))*|(\[[0-9]{1,3}(\.[0-9]{1,3}){3}\]))"
    regex = f"{local}@{domain}"
    print(f"My regular expression is {regex}")
    print("It works as")
    print("The local starts with at least one character not including a \".\" because it can't start with that " +
        "then after theres a parenthesis making a group in which there can be 0 or more of whats inside " +
        "whats inside is a \".\" with the \ to denote an acutal period and any amount of characters after it " +
        "which makes it so that the local part cannot end in a dot as well " +
        "for the quote rules there is a seperate rule at the end which | (ors) the entire first part of the expression " +
        "with the second half which basically says you can abide by the first halfs rules or if it is between quotes " +
        "there can be any amount of characters as well as any amount of \".\"s"
    )
    print("For the label seciton of the domain ([a-z0-9]([a-z0-9\-]*[a-z0-9])? this section reeats twice in the regex " +
          "It states that the domain can start with a lowercase letter or number and then can be followed by any amount of the same including -'s " +
          "but must be ended in a lowercase letter or number, then all of that is ended with a ? to say that the aformentioned section is optional " +
          "then after we concatenate that with any amount of the label starting with a period so we can get strings like gmail.com. That section is then " +
          "| with a section describing an IP address it has to start adn end with square brackets then inside we can have 1-3 digits which then is followed " +
          "by a . and between 1-3 digits repeated 3 more times denoted by the \{3\}"
          )

if __name__ == "__main__":
    main()
