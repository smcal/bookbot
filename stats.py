def get_num_words(textToCheck):
    return len(textToCheck.split())

def get_num_chars(textToCheck):
    totalChars = {}
    tempText = textToCheck.lower()

    for c in tempText:
        if c in totalChars:
            totalChars[c] += + 1
        else:
            totalChars[c] = 1
    
    return totalChars

def ConvertDictToList(dict):
    retList = []
    for i in dict:
        retList.append({"name": i, "num": dict[i]})
    return retList

def sort_on(items):
    return items["num"]