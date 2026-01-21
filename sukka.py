def check_float(value):
    value = value.replace(",", ".")

    while True:
        try:
            test = float(value)
            return value
        except ValueError:
            if value == "-":
                return value
            else:
                print("Arvo ei kelpaa")
                value = input("Anna kokonais- tai desimaaliluku: ")
            
def adjusted_search_ag(measures):
    print(measures)
    suitables = []

    ca = "-"
    cy = "-"

    cb1= "-"
  
    cd = "-"
    ce = "-"
    cf = "-"

    cb = measures[0]
    cc = measures[1]
    cg = measures[2]

    stockings_ral = lastofa_universal["AG"] + lastofa_cotton["AG"]
    marginal = int(input("Aseta marginaali +: "))

    for stocking in stockings_ral:
    
        if float(cb) >= float(stocking["circumferences_cm"]["cB"][0])  and float(cb) <= float(stocking["circumferences_cm"]["cB"][1]):
            
            if cb1 == "-" or float(cb1) >= float(stocking["circumferences_cm"]["cB1"][0])  and float(cb1) <= float(stocking["circumferences_cm"]["cB1"][1]) :
    
                if float(cc) >= float(stocking["circumferences_cm"]["cC"][0])  - marginal and float(cc) <= float(stocking["circumferences_cm"]["cC"][1]):

                    if float(cg) >= float(stocking["circumferences_cm"]["cG"][0])  and float(cg)  <= float(stocking["circumferences_cm"]["cG"][1]):
                        
                        suitables.append(stocking)

    print(suitables)
                

def find_ad():  
    suitables = []

    stockings_ral = lastofa_cotton["AD"] + lastofa_universal["AD"]
    stockings_usa = venosan["AD"]

    # ld = check_float(input("Anna pituusmitta lD: "))
    # la = check_float(input("Anna pituusmitta lA: "))
    
    # ca = check_float(input("Anna cA: "))
    # cy = check_float(input("Anna cY: "))
    # cb =  check_float(input("Anna cB: "))
    # cb1 = check_float(input("Anna cB1: "))
    # cc = check_float(input("Anna cC: "))
    # cd = check_float(input("Anna cD: "))

    ca = "-"
    cy = "-"
    cb = 23
    cb1 = 30
    cc = 39
    cd = 37


    for stocking in stockings_ral:
        
        
        if ca == "-" or float(ca) >= float(stocking["circumferences_cm"]["cA"][0]) and float(ca) <= float(stocking["circumferences_cm"]["cA"][1]):                
        
            if cy == "-" or float(cy) >= float(stocking["circumferences_cm"]["cY"][0]) and float(cy) <= float(stocking["circumferences_cm"]["cY"][1]):
                    
                if float(cb) >= float(stocking["circumferences_cm"]["cB"][0]) and float(cb) <= float(stocking["circumferences_cm"]["cB"][1]):
            
                    if cb1 == "-" or float(cb1) >= float(stocking["circumferences_cm"]["cB1"][0]) and float(cb1) <= float(stocking["circumferences_cm"]["cB1"][1]):
            
                        if float(cc) >= float(stocking["circumferences_cm"]["cC"][0]) and float(cc) <= float(stocking["circumferences_cm"]["cC"][1]):

                            if float(cd) >= float(stocking["circumferences_cm"]["cD"][0]) and float(cd) <= float(stocking["circumferences_cm"]["cD"][1]):
                                suitables.append(stocking)
                                

    for stocking in stockings_usa:
                        
        if float(cb) >= float(stocking["circumferences_cm"]["cB"][0]) and float(cb) <= float(stocking["circumferences_cm"]["cB"][1]):
                          
            if float(cc) >= float(stocking["circumferences_cm"]["cC"][0]) and float(cc) <= float(stocking["circumferences_cm"]["cC"][1]):

                if float(cd) >= float(stocking["circumferences_cm"]["cD"][0]) and float(cd) <= float(stocking["circumferences_cm"]["cD"][1]):
                    suitables.append(stocking)


    for suitable in suitables:
        print(suitable["size"], suitable['circumferences_cm']["cB"], suitable['circumferences_cm']["cC"])

    if suitables == []:
        print("Ei löytynyt sopivia malleja")
        

def find_ag():

    suitables = []
 
    stockings_ral = lastofa_cotton["AG"] + lastofa_universal["AG"]
    stockings_usa = venosan["AG"]

    # length = check_float(input("Anna pituusmitta lG: "))
    # cb =  check_float(input("Anna cB: "))
    # cb1 = check_float(input("Anna cB1: "))
    # cc = check_float(input("Anna cC: "))
    # # ce = check_float(input("Anna cE: "))
    # # cf = check_float(input("Anna cF: "))
    # cg = check_float(input("Anna cG: "))

    ca = "-"
    cy = "-"
    cb = 23
    cb1= "-"
    cc = 31
    cd = "-"
    ce = "-"
    cf = "-"
    cg = 51

    measures = [cb, cc, cg]
 

    for stocking in stockings_ral:
    
        if float(cb) >= float(stocking["circumferences_cm"]["cB"][0]) and float(cb) <= float(stocking["circumferences_cm"]["cB"][1]):
            
            if cb1 == "-" or float(cb1) >= float(stocking["circumferences_cm"]["cB1"][0]) and float(cb1) <= float(stocking["circumferences_cm"]["cB1"][1]):
    
                if float(cc) >= float(stocking["circumferences_cm"]["cC"][0]) and float(cc) <= float(stocking["circumferences_cm"]["cC"][1]):

                    if float(cg) >= float(stocking["circumferences_cm"]["cG"][0]) and float(cg) <= float(stocking["circumferences_cm"]["cG"][1]):
                        
                        suitables.append(stocking)

    for stocking in stockings_usa:
    
        if float(cb) >= float(stocking["circumferences_cm"]["cB"][0]) and float(cb) <= float(stocking["circumferences_cm"]["cB"][1]):

            if float(cc) >= float(stocking["circumferences_cm"]["cC"][0]) and float(cc) <= float(stocking["circumferences_cm"]["cC"][1]):

                if float(cg) >= float(stocking["circumferences_cm"]["cG"][0]) and float(cg) <= float(stocking["circumferences_cm"]["cG"][1]):
                    
                    suitables.append(stocking)
                              

    for suitable in suitables:
        print(suitable["size"], suitable['circumferences_cm'])

    if suitables == []:
        command = input("Täysin mittoihin sopivia malleja ei löytynyt. Haluatko hakea hieman mitoista poikkeavia malleja? K/E: ")

        if command == "K" or command == "k":
            adjusted_search_ag(measures)

            #   ["cB"], suitable['circumferences_cm']["cC"], suitable['circumferences_cm']["cG"])
    # low = suitable['circumferences_cm']["cB"][0]
    # top = suitable['circumferences_cm']["cB"][1]
    # print(f"{low} - {top}")

def find_at():
    print("sukkahousut eivät ole vielä saatavilla")




lastofa_universal = {
    "AD": [
        {"size": "Lastofa Universal AD I", "circumferences_cm": {"cA": (19, 23), "cY": (28, 32), "cB": (19, 20), "cB1": (23, 29), "cC": (29, 36), "cD": (28, 35)}, "lengths_cm": {"lA": None, "lD": None, "lG": None}},
        {"size": "Lastofa Universal AD II", "circumferences_cm": {"cA": (20, 24), "cY": (29, 34), "cB": (20, 22), "cB1": (25, 32), "cC": (32, 40), "cD": (30, 38)}, "lengths_cm": {"lA": None, "lD": None, "lG": None}},
        {"size": "Lastofa Universal AD III", "circumferences_cm": {"cA": (21, 25), "cY": (30, 35), "cB": (22, 24.5), "cB1": (27, 34), "cC": (34, 43), "cD": (33, 41)}, "lengths_cm": {"lA": None, "lD": None, "lG": None}},
        {"size": "Lastofa Universal AD IV", "circumferences_cm": {"cA": (22, 26), "cY": (32, 36), "cB": (24.5, 27), "cB1": (30, 37), "cC": (37, 45), "cD": (35, 44)}, "lengths_cm": {"lA": None, "lD": None, "lG": None}},
        {"size": "Lastofa Universal AD V", "circumferences_cm": {"cA": (22, 27), "cY": (33, 38), "cB": (27, 30), "cB1": (33, 40), "cC": (39, 48), "cD": (37, 47)}, "lengths_cm": {"lA": None, "lD": None, "lG": None}},
        {"size": "Lastofa Universal AD VI", "circumferences_cm": {"cA": (24, 28), "cY": (34, 39), "cB": (30, 33), "cB1": (37, 44), "cC": (41, 52), "cD": (39, 51)}, "lengths_cm": {"lA": None, "lD": None, "lG": None}}
    ],
    "AG": [
        {"size": "Lastofa Universal AG I", "circumferences_cm": {"cA": (19, 23), "cY": (28, 32), "cB": (19, 20), "cB1": (23, 29), "cC": (29, 36), "cD": (28, 35), "cE": (31, 40), "cF": (39, 53), "cG": (46, 56)}, "lengths_cm": {"lA": None, "lG": None}},
        {"size": "Lastofa Universal AG I+", "circumferences_cm": {"cA": (19, 23), "cY": (28, 32), "cB": (19, 20), "cB1": (23, 29), "cC": (29, 36), "cD": (28, 35), "cE": (31, 40), "cF": (39, 53),"cG": (56, 67)}, "lengths_cm": {"lA": None, "lG": None}},
        {"size": "Lastofa Universal AG II", "circumferences_cm": {"cA": (20, 24), "cY": (29, 34), "cB": (20, 22), "cB1": (25, 32), "cC": (32, 40), "cD": (30, 38), "cE": (35, 43), "cF": (41, 56), "cG": (49, 60)}, "lengths_cm": {"lA": None, "lG": None}},
        {"size": "Lastofa Universal AG II+", "circumferences_cm": {"cA": (20, 24), "cY": (29, 34), "cB": (20, 22), "cB1": (25, 32), "cC": (32, 40), "cD": (30, 38), "cE": (35, 43), "cF": (41, 56), "cG": (60, 71)}, "lengths_cm": {"lA": None, "lG": None}},
        {"size": "Lastofa Universal AG III", "circumferences_cm": {"cA": (21, 25), "cY": (30, 35), "cB": (22, 24.5), "cB1": (27, 34), "cC": (34, 43), "cD": (33, 41), "cE": (37, 47), "cF": (45, 60), "cG": (52, 63)}, "lengths_cm": {"lA": None, "lG": None}},
        {"size": "Lastofa Universal AG III+", "circumferences_cm": {"cA": (21, 25), "cY": (30, 35), "cB": (22, 24.5), "cB1": (27, 34), "cC": (34, 43), "cD": (33, 41), "cE": (37, 47), "cF": (45, 60), "cG": (63, 74)}, "lengths_cm": {"lA": None, "lG": None}},
        {"size": "Lastofa Universal AG IV", "circumferences_cm": {"cA": (22, 26), "cY": (32, 36), "cB": (24.5, 27), "cB1": (30, 37), "cC": (37, 45), "cD": (35, 44), "cE": (39, 49), "cF": (46, 62), "cG": (56, 67)}, "lengths_cm": {"lA": None, "lD": None, "lG": None}},
        {"size": "Lastofa Universal AG IV+", "circumferences_cm": {"cA": (22, 26), "cY": (32, 36), "cB": (24.5, 27), "cB1": (30, 37), "cC": (37, 45), "cD": (35, 44), "cE": (39, 49), "cF": (46, 62), "cG": (67, 79)}, "lengths_cm": {"lA": None, "lD": None, "lG": None}},
        {"size": "Lastofa Universal AG V", "circumferences_cm": {"cA": (22, 27), "cY": (33, 38), "cB": (27, 30), "cB1": (33, 40), "cC": (39, 48), "cD": (37, 47), "cE": (41, 52), "cF": (47, 64), "cG": (58, 72)}, "lengths_cm": {"lA": None, "lD": None, "lG": None}},
        {"size": "Lastofa Universal AG V+", "circumferences_cm": {"cA": (22, 27), "cY": (33, 38), "cB": (27, 30), "cB1": (33, 40), "cC": (39, 48), "cD": (37, 47), "cE": (41, 52), "cF": (47, 64), "cG": (72, 84)}, "lengths_cm": {"lA": None, "lD": None, "lG": None}},
        {"size": "Lastofa Universal AG VI", "circumferences_cm": {"cA": (24, 28), "cY": (34, 39), "cB": (30, 33), "cB1": (37, 44), "cC": (41, 52), "cD": (39, 51), "cE": (43, 56), "cF": (49, 68), "cG": (62, 76)}, "lengths_cm": {"lA": None, "lD": None, "lG": None}},
        {"size": "Lastofa Universal AG VI+", "circumferences_cm": {"cA": (24, 28), "cY": (34, 39), "cB": (30, 33), "cB1": (37, 44), "cC": (41, 52), "cD": (39, 51), "cE": (43, 56), "cF": (49, 68), "cG": (76, 89)}, "lengths_cm": {"lA": None, "lD": None, "lG": None}}
    ],
    "AT": [
        {"size": "Lastofa Universal AT I", "circumferences_cm": {"cA": (19, 23), "cY": (28, 32), "cB": (19, 20), "cB1": (23, 29), "cC": (29, 36), "cD": (28, 35), "cG": (46, 67), "cT": (70, 90), "cT/U": (75, 100)}, "lengths_cm": {"lA": None, "lD": None, "lG": None}},
        {"size": "II", "circumferences_cm": {"cA": (20, 24), "cY": (29, 34), "cB": (20, 22), "cB1": (25, 32), "cC": (32, 40), "cD": (30, 38), "cG": (49, 71), "cT": (75, 105), "cT/U": (80, 110)}, "lengths_cm": {"lA": None, "lD": None, "lG": None}},
        {"size": "III", "circumferences_cm": {"cA": (21, 25), "cY": (30, 35), "cB": (22, 24.5), "cB1": (27, 34), "cC": (34, 43), "cD": (33, 41), "cG": (52, 74), "cT": (80, 110), "cT/U": (85, 120)}, "lengths_cm": {"lA": None, "lD": None, "lG": None}},
        {"size": "IV", "circumferences_cm": {"cA": (22, 26), "cY": (32, 36), "cB": (24.5, 27), "cB1": (30, 37), "cC": (37, 45), "cD": (35, 44), "cG": (56, 79), "cT": (90, 120), "cT/U": (95, 130)}, "lengths_cm": {"lA": None, "lD": None, "lG": None}},
        {"size": "V", "circumferences_cm": {"cA": (22, 27), "cY": (33, 38), "cB": (27, 30), "cB1": (33, 40), "cC": (39, 48), "cD": (37, 47), "cG": (58, 84), "cT": (95, 125), "cT/U": (100, 135)}, "lengths_cm": {"lA": None, "lD": None, "lG": None}},
        {"size": "VI", "circumferences_cm": {"cA": (24, 28), "cY": (34, 39), "cB": (30, 33), "cB1": (37, 44), "cC": (41, 52), "cD": (39, 51), "cG": (62, 89), "cT": (100, 130), "cT/U": (105, 140)}, "lengths_cm": {"lA": None, "lD": None, "lG": None}}
    ]
}

lastofa_cotton = {
    "AD": [
        {"size": "Lastofa Cotton AD I", "circumferences_cm": {"cA": (19.5, 20), "cY": (26, 30), "cB": (19.5, 20), "cB1": (24, 27), "cC": (28, 33), "cD": (29, 32)}, "lengths_cm": {"lA": None, "lD": None, "lG": None}},
        {"size": "Lastofa Cotton AD I+", "circumferences_cm": {"cA": (19.5, 20), "cY": (26, 30), "cB": (19.5, 20), "cB1": (25, 29),"cC": (32, 37), "cD": (32, 36)}, "lengths_cm": {"lA": None, "lD": None, "lG": None}},
        {"size": "Lastofa Cotton AD II", "circumferences_cm": {"cA": (20, 22), "cY": (27, 32), "cB": (20, 22), "cB1": (25, 29),"cC": (31, 36), "cD": (30, 35)}, "lengths_cm": {"lA": None, "lD": None, "lG": None}},
        {"size": "Lastofa Cotton AD II+", "circumferences_cm": {"cA": (20, 22), "cY": (27, 32), "cB": (20, 22), "cB1": (27, 31),"cC": (35, 41), "cD": (34, 40)}, "lengths_cm": {"lA": None, "lD": None, "lG": None}},
        {"size": "Lastofa Cotton AD III", "circumferences_cm": {"cA": (22, 24.5), "cY": (29, 34), "cB": (22, 24.5), "cB1": (27, 31), "cC": (32, 39), "cD": (32, 38)}, "lengths_cm": {"lA": None, "lD": None}},
        {"size": "Lastofa Cotton AD III+", "circumferences_cm": {"cA": (22, 24.5), "cY": (29, 34), "cB": (22, 24.5), "cB1": (29, 33), "cC": (38, 45), "cD": (36, 43)}, "lengths_cm": {"lA": None, "lD": None}},
        {"size": "Lastofa Cotton AD IV", "circumferences_cm": {"cA": (24.5, 27), "cY": (30, 37), "cB": (24.5, 27), "cB1": (29, 33), "cC": (35, 43), "cD": (33, 42)}, "lengths_cm": {"lA": None, "lD": None}},
        {"size": "Lastofa Cotton AD IV+", "circumferences_cm": {"cA": (24.5, 27), "cY": (30, 37), "cB": (24.5, 27), "cB1": (32, 36), "cC": (40, 49), "cD": (39, 48)}, "lengths_cm": {"lA": None, "lD": None}},
        {"size": "Lastofa Cotton AD V", "circumferences_cm": {"cA": (27, 30), "cY": (32, 39), "cB": (27, 30), "cB1": (31, 36), "cC": (37, 46), "cD": (35, 45)}, "lengths_cm": {"lA": None, "lD": None}},
        {"size": "Lastofa Cotton AD V+", "circumferences_cm": {"cA": (27, 30), "cY": (32, 39), "cB": (27, 30), "cB1": (34, 39), "cC": (42, 52), "cD": (41, 51)}, "lengths_cm": {"lA": None, "lD": None}},
        {"size": "Lastofa Cotton AD VI", "circumferences_cm": {"cA": (30, 33), "cY": (33, 41), "cB": (30, 33), "cB1": (35, 40), "cC": (39, 49), "cD": (37, 48)}, "lengths_cm": {"lA": None, "lD": None}},
        {"size": "Lastofa Cotton AD VI+", "circumferences_cm": {"cA": (30, 33), "cY": (33, 41), "cB": (30, 33), "cB1": (38, 43), "cC": (44, 55), "cD": (43, 54)}, "lengths_cm": {"lA": None, "lD": None}} 
    ],

    "AG": [
        {"size": "Lastofa Cotton AG I", "circumferences_cm": {"cA": (19.5, 20), "cY": (26, 30), "cB": (19.5, 20), "cB1": (24, 27), "cC": (28, 33), "cD": (29, 32), "cE": (28, 36), "cF": (39, 47), "cG": (44, 53)}, "lengths_cm": {"lA": None, "lD": None, "lG": None}},
        {"size": "Lastofa Cotton AG I+", "circumferences_cm": {"cA": (19.5, 20), "cY": (26, 30), "cB": (19.5, 20), "cB1": (24, 27), "cC": (28, 33), "cD": (29, 32), "cE": (28, 36),"cF": (47, 55), "cG": (51, 60)}, "lengths_cm": {"lA": None, "lD": None, "lG": None}},
        {"size": "Lastofa Cotton AG II", "circumferences_cm": {"cA": (20, 22), "cY": (27, 32), "cB": (20, 22), "cB1": (25, 29), "cC": (31, 36), "cD": (30, 35), "cE": (32, 40), "cF": (41, 50), "cG": (46, 56)}, "lengths_cm": {"lA": None, "lD": None, "lG": None}},
        {"size": "Lastofa Cotton AG II+", "circumferences_cm": {"cA": (20, 22), "cY": (27, 32), "cB": (20, 22), "cB1": (25, 29), "cC": (31, 36), "cD": (30, 35), "cE": (32, 40), "cF": (49, 58), "cG": (54, 63)}, "lengths_cm": {"lA": None, "lD": None, "lG": None}},
        {"size": "Lastofa Cotton AG III", "circumferences_cm": {"cA": (22, 24.5), "cY": (29, 34), "cB": (22, 24.5), "cB1": (27, 31), "cC": (32, 39), "cD": (32, 38), "cE": (34, 42), "cF": (45, 54), "cG": (50, 60)}, "lengths_cm": {"lA": None, "lD": None, "lG": None}},
        {"size": "Lastofa Cotton AG III+", "circumferences_cm": {"cA": (22, 24.5), "cY": (29, 34), "cB": (22, 24.5), "cB1": (27, 31), "cC": (32, 39), "cD": (32, 38), "cE": (34, 42), "cF": (53, 62), "cG": (58, 68)}, "lengths_cm": {"lA": None, "lD": None, "lG": None}},
        {"size": "Lastofa Cotton AG IV", "circumferences_cm": {"cA": (24.5, 27), "cY": (30, 37), "cB": (24.5, 27), "cB1": (29, 33), "cC": (35, 43), "cD": (33, 42), "cE": (36, 46), "cF": (46, 57), "cF for AG wide": (56, 66), "cG": (53, 64), "cG for AG wide": (63, 74)}, "lengths_cm": {"lA": None, "lD": None, "lG": None}},
        {"size": "Lastofa Cotton AG V", "circumferences_cm": {"cA": (27, 30), "cY": (32, 39), "cB": (27, 30), "cB1": (31, 36), "cC": (37, 46), "cD": (35, 45), "cE": (38, 49), "cF": (47, 60), "cF for AG wide": (58, 69), "cG": (57, 70), "cG for AG wide": (67, 79)}, "lengths_cm": {"lA": None, "lD": None, "lG": None}},
        {"size": "Lastofa Cotton AG VI", "circumferences_cm": {"cA": (30, 33), "cY": (33, 41), "cB": (30, 33), "cB1": (35, 40), "cC": (39, 49), "cD": (37, 48), "cE": (40, 52), "cF": (49, 62), "cF for AG wide": (59, 71), "cG": (61, 80), "cG for AG wide": (71, 88)}, "lengths_cm": {"lA": None, "lD": None, "lG": None}}
    ],
    "AT": [
        {"size": "I", "circumferences_cm": {"cA": (19.5, 20), "cY": (26, 30), "cB": (19.5, 20), "cB1": (24, 27), "cC": (28, 33), "cD": (29, 32), "cG": (42, 55), "cT": (62, 84), "cT/U": (70, 92)}, "lengths_cm": {"lA": None, "lD": None, "lG": None}},
        {"size": "II", "circumferences_cm": {"cA": (20, 22), "cY": (27, 32), "cB": (20, 22), "cB1": (25, 29), "cC": (31, 36), "cD": (30, 35), "cG": (44, 58), "cT": (67, 89), "cT/U": (75, 97)}, "lengths_cm": {"lA": None, "lD": None, "lG": None}},
        {"size": "III", "circumferences_cm": {"cA": (22, 24.5), "cY": (29, 34), "cB": (22, 24.5), "cB1": (27, 31), "cC": (32, 39), "cD": (32, 38), "cG": (48, 62), "cT": (74, 98), "cT/U": (83, 105)}, "lengths_cm": {"lA": None, "lD": None, "lG": None}},
        {"size": "IV", "circumferences_cm": {"cA": (24.5, 27), "cY": (30, 37), "cB": (24.5, 27), "cB1": (29, 33), "cC": (35, 43), "cD": (33, 42), "cG": (50, 67), "cT": (80, 102), "cT/U": (90, 110)}, "lengths_cm": {"lA": None, "lD": None, "lG": None}},
        {"size": "VI", "circumferences_cm": {"cA": (30, 33), "cY": (33, 41), "cB": (30, 33), "cB1": (35, 40), "cC": (39, 49), "cD": (37, 48), "cG": (56, 80), "cT": (90, 115), "cT/U": (100, 125)}, "lengths_cm": {"lA": None, "lD": None, "lG": None}}
    ]
}

venosan = {
    "AD":[
         {"size": "Venosan AD S", "circumferences_cm": {"cB": (20, 23), "cC": (29, 39), "cD": (28, 38)}, "lengths_cm": {"lA": None, "lD": None}},
         {"size": "Venosan AD M", "circumferences_cm": {"cB": (23, 26), "cC": (33, 42), "cD": (32, 41)}, "lengths_cm": {"lA": None, "lD": None}},
         {"size": "Venosan AD L", "circumferences_cm": {"cB": (26, 29), "cC": (36, 45), "cD": (35, 44)}, "lengths_cm": {"lA": None, "lD": None}},
         {"size": "Venosan AD XL", "circumferences_cm": {"cB": (29, 31), "cC": (39, 47), "cD": (38, 46)}, "lengths_cm": {"lA": None, "lD": None}},
    ],

    "AG":[
         {"size": "Venosan AG S", "circumferences_cm": {"cB": (19, 20), "cC": (29, 36), "cD": (28, 35), "cG": (48, 63)}, "lengths_cm": {"lA": None, "lG": None}},
         {"size": "Venosan AG M", "circumferences_cm": {"cB": (23, 26), "cC": (33, 42), "cD": (32, 41), "cG": (54, 67)}, "lengths_cm": {"lA": None, "lG": None}},
         {"size": "Venosan AG L", "circumferences_cm": {"cB": (26, 29), "cC": (36, 45), "cD": (35, 44), "cG": (58, 72)}, "lengths_cm": {"lA": None, "lG": None}},
         {"size": "Venosan AG XL", "circumferences_cm": {"cB": (29, 31), "cC": (39, 47), "cD": (38, 46), "cG": (63, 74)}, "lengths_cm": {"lA": None, "lG": None}},
    ],

    }

type = ""

while True:

    type = input("Anna sukan malli AD, AG tai AT: ")

    if type == "AD" or type == "ad" or type == "Ad":
        find_ad()
    elif type == "AG" or type == "ag" or type == "Ag":
        find_ag()

    
    elif type == "AT" or type == "at" or type == "At":
        find_at()

    elif type == "x":
        print("lopetetaan")
        break

    else:
        print("ei sopiva arvo")


            

                   



        



