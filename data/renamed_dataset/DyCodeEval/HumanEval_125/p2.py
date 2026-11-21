def f(a):
    """
    Given a user's interest profile text, create a system that processes their interests for the friend recommendation engine. The system should first attempt to separate interests by spaces, and if no spaces are found, it should try splitting by commas. If the text contains neither spaces nor commas, return the count of interests containing lowercase letters that appear in odd positions of the alphabet (where 'a'=0, 'b'=1, etc.) as a measure of interest complexity. This processing helps identify common interests between users and improves friend matching accuracy.
    

    """
    if " " in a:
        return a.split()
    elif "," in a:
        return a.replace(',',' ').split()
    else:
        return len([i for i in a if i.islower() and ord(i)%2 == 0])
