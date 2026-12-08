# https://www.codewars.com/kata/554e4a2f232cdd87d9000038
"""
Task:
Deoxyribonucleic acid (DNA) is a chemical found in the nucleus
of cells and carries the "instructions" for the development
and functioning of living organisms.

If you want to know more: http://en.wikipedia.org/wiki/DNA

In DNA strings, symbols "A" and "T" are complements of each other,
as "C" and "G". Your function receives one side of the
DNA (string, except for Haskell); you need to return the
other complementary side.
DNA strand is never empty or there is
no DNA at all (again, except for Haskell).

More similar exercise are found
here: http://rosalind.info/problems/list-view/ (source)

Example: (input --> output)

"ATTGC" --> "TAACG"
"GTAT" --> "CATA"
"""


def DNA_strand(dna):
    result = ""
    string_list = list(dna)
    reference_dict = {
        "A": "T",
        "T": "A",
        "C": "G",
        "G": "C",
    }
    for i in range(0, len(string_list)):
        if string_list[i] in reference_dict.keys():
            string_list[i] = reference_dict[string_list[i]]
        result += string_list[i]
    return result


def main():
    assert DNA_strand("ATTGC") == "TAACG"


if __name__ == "__main__":
    main()


"""Best practice
pairs = {'A':'T','T':'A','C':'G','G':'C'}
def DNA_strand(dna):
    return ''.join([pairs[x] for x in dna])
"""
