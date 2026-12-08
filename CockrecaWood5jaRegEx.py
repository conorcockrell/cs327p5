import re

class CockrecaWood5jaRegEx():
    def getAllEmails():
        results = []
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

        with open ("clinton-33727-emails-by-wiki-03.txt", "r", encoding="utf-8") as file:
            for line in file:
                for message in pattern.finditer(line):
                    email = message.group(0).lower()
                    split = email.rsplit("@", 1)
                    local_section = split[0]
                    domain_section = split[1]
                    if (len(local_section) <= 64 and len(domain_section) <= 255 and len(email) <= 254):
                        results.append(email)

        return results


def main():
    # CockrecaWood5jaRegEx.testRegEx()
    print("****** Project 5 Output ******")
    local = r"(([a-z0-9!#$%&*+\-/=?^_`{|}~]+(\.[a-z0-9!#$%&*+\-/=?^_`{|}~]+)*)|(\"[a-z0-9!#$%&*+\-/=?^_`{|}~\.]+\"))"
    domain = r"(([a-z0-9]([a-z0-9\-]*[a-z0-9])?)((\.[a-z0-9]([a-z0-9-]*[a-z0-9])?))*|(\[[0-9]{1,3}(\.[0-9]{1,3}){3}\]))"
    regex = f"{local}@{domain}"
    print(f"My regular expression is {regex}")
    print("It works as")
    print("The local starts with at least one character not including a \".\" because it can't start with that " +
        "then after there's a parenthesis making a group in which there can be 0 or more of what's inside " +
        "what's inside is a \".\" with the \\ to denote an actual period and one or more characters after it " +
        "which makes it so that the local part cannot end in a dot as well " +
        "for the quote rules there is a separate rule at the end which | (ors) the entire first part of the expression " +
        "with the second half which basically says you can abide by the first half's rules or if it is between quotes " +
        "there can be any amount of characters as well as any amount of \".\"s"
    )
    print("For the label section of the domain ([a-z0-9]([a-z0-9\\-]*[a-z0-9])? this section repeats twice in the regex " +
          "It states that the domain can start with a lowercase letter or number and then can be followed by any amount of the same including -'s " +
          "but must be ended in a lowercase letter or number, then all of that is ended with a ? making the middle and last characters optional " +
          "then after we concatenate that with any amount of the label starting with a period so we can get strings like gmail.com. That section is then " +
          "| with a section describing an IP address it has to start and end with square brackets then inside we can have 1-3 digits which then is followed " +
          "by a . and between 1-3 digits repeated 3 more times denoted by the {3}. For the pattern re.IGNORECASE is used so that we treat every letter as a lowercase " +
          "when searching this allows us to just use a-z when talking about chracters for the regex"
          )

    emails = CockrecaWood5jaRegEx.getAllEmails()
    totalNum = len(emails)
    print(f"The total # of email addresses is {totalNum}")
    uniqueEmails = set(emails)
    numUnique = len(uniqueEmails)
    print(f"The total # of unique email addresses is {numUnique}")
    # created the file with unique emails in it
    # with open("CockrecaWood5ja_all_emailaddresses.txt", "w") as file:
    #     for email in uniqueEmails:
    #         file.write(email + "\n")
    # Map of emails to counts
    email_map = {}
    for email in emails:
        email_map[email] = email_map.get(email, 0) + 1
    # Sorted map of emails to counts
    sorted_map = dict(sorted(email_map.items(), key=lambda item: item[1], reverse=True))
    i = 0
    print("List of most frequent emails:")
    with open("CockrecaWood5ja_sorted_emailaddresses.txt", "w") as file:
        for email, count in sorted_map.items():
            file.write(email + ": " + str(count) + "\n")
            # Prints the 10 most common emails
            if i < 10:
                print(email + ": " + str(count))
                i += 1
if __name__ == "__main__":
    main()
