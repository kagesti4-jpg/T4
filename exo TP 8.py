# ----------------------exercice1------------------------
# def analyze_scores(scores):
# average= sum(scores) / len(scores)
# below_average= []
# above_average = []
# for number in results:
#     if number >= average:
#         above_average.append(number)
#     else:
#         below_average.append(number)        






# --------------------exo2------------------    

# def analyze_expenses(*args,  **kwargs):
#     total=sum(args)+sum(kwargs.values())
#     print("total expenses:", total)
#     print("expenses with names:", len(kwargs))
#     print("details: ")
#     for name, amount in sorted(kwargs.items()):
#         print(f"-{name}: {amount}")
# analyze_expenses(20,45,35, taxi=15, resto=40, cinema=25)      
# 
# 
# 
# 
# -------------------------------- exo 3 --------------------------------
# 





# names=["bassem" ,"chakib" , "yasser" , "fadi" ]
# notes=[16 , 12 , 8 , 14]

# uppercase=list(map(lambda name: name.upper(),names))
# filtredNames=list(filter(lambda student: student[1] > 12,zip(uppercase , notes)))
# print(filtredNames)






# --------------------------- exo 4 -----------------------------
        
def word_count(text):
    words=text.lower().split()
    freq_dict= {}
    for word in words:
        word= word.strip()
        if word in freq_dict:
            freq_dict[word] += 1
        else:
            freq_dict[word]   
    return freq_dict         
input_text= "hello word hello"
result= word_count(input_text)
print(f"input: word_count[]")