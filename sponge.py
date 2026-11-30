def sponge_case(sentence):

    # Helper function for one word
    def sponge_case_word(word):

        norm_word = []
        lower_char = False

        for i in range(len(word)):

            if lower_char:
                norm_word.append(word[i].upper())
                lower_char = False
            else:
                norm_word.append(word[i].lower())
                lower_char = True

        return "".join(norm_word)

    sentence_split = sentence.split()
    final_result = []

    for word in sentence_split:

        new_word = sponge_case_word(word)
        final_result.append(new_word)


    return " ".join(final_result)

# Time Complexity: O(n)
# Space Complexity: O(n)

# Test cases
assert sponge_case("spongebob") == "sPoNgEbOb"
assert sponge_case("Who are YOU calling A Pinhead") == "wHo aRe yOu cAlLiNg a pInHeAd"
assert sponge_case("WHAT is UP my dude") == "wHaT iS uP mY dUdE"
assert sponge_case("E") == "e"
assert sponge_case("e") == "e"

print("All tests passed!")
print("Discuss time and space complexity if there's time remaining")