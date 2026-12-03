import json
pokedex = open("./pokedex.json", encoding="utf8")
data = json.load(pokedex)

def lang():
    language = input("What language do you want to see your pokemon in? 1 for English/2 for Japanese/3 for Chinese/4 for French")
    for pokemon in data:
        if language == "1":
            print(pokemon["name"]["english"])
        elif language == "2":
            print(pokemon["name"]["japanese"])
        elif language == "3":
            print(pokemon["name"]["chinese"])
        elif language == "4":
            print(pokemon["name"]["french"])
lang()

def type():
    question = input("What pokemon type are you looking for?")
    found = False
    for pokemon in data:
        if question in [pokemon_type.lower() for pokemon_type in pokemon["type"]]:
            print(pokemon["name"]["english"])
            found=True
    if not found:
        print(f"Theres no valid {question}type")
type()

def poke():
    ask = input("What kind of pokemon are you looking for?")
    found = False
    for pokemon in data:
        if ask.lower() in pokemon["name"]["english"].lower():
            print(pokemon["name"]["english"])
            found=True                                                      
    if found==False:                                                                                                                               
        print(f"Theres no valid {ask} pokemon")  
poke()

moves = open("./moves.json", encoding="utf8")
cheese = json.load(moves)

def cookie():
    banana = input("What pokemon's possible moves would you like to see?")
    for pokemon in data:
        if banana.lower() in pokemon["name"]["english"].lower():
            for moves in cheese:
                if moves['type'] in pokemon["type"]:
                    print(moves["ename"])
            break
cookie()

    #     x+=1
    #     if banana.lower() in pokemon["name"]["english"].lower():
    #         y=x
    #         z=True                                       
    # if z==True:                                                                                                                               
    #     print(f"There are no valid pokemon for {banana}")
    #     if moves['type'] in pokemon['type']:
    #         print(moves["ename"])

#find id and append to list
poke()

#Based on user input, show all moves that a pokemon could learn based on their type. For example, if Charizard is fire/fyling, show all fire and flying moves. HINT import the moves.json file too!

# import json
# moves = open("./moves.json", encoding="utf8")
# cheese = json.load(moves)
# check for type, return ename
# def apple():
#     ask = input("What pokemon's possible moves would you like to see?")
#     if ask["name"]["english"] in cheese["name"]["english"]:
#         for moves in cheese:
#             print(moves["ename"])                                        
#         else:                                                                                                                               
#             print(f"Theres no valid {ask} pokemon move")   
# apple()
