'''
(Home  work)
Write  a  program  to  determine  frequency  of  each  vowel  in  the  string  in  alphabetical  order (Ignoring  the  case)

Let  input  be  RamA    raO
What  is  the  output ?  --->  {'A' : 3 , 'O' : 1}
'''
# def  freq_vowel(str):
# 	How  to  return  dictionary  with  each  vowel  and  its  frequency
# # End  of  the function	
# How  to  read  string
# How  to  call  freq_vowel()  function
# How  to  print  the  result
freq = {}
def freq_vowel(str):
    upr = str.upper()
    for x in upr:
        if x in 'AEIOU':
            if x not in freq:
                freq[x] = 1
            else:
                freq[x] += 1
    return freq
str = input("Enter the String: ")
print(freq_vowel(str))