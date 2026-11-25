#using dictionary for teachers real vs fake images --> allows to directly collect image 
    #easier to lookup due to label
    #better for grouping in teachers categories 

Hamilton={
    "Hamilton.png":True,
    "Hamilton_bigchange.png":False,
    "Hamilton_smallchange.png":False}

Rose={
    "Rose.png":True,
    "Rose small change.png":False,
    "Rose big change.png":False}

Kamkar={
    "Kamkar.png":True,
    "Kamkar_smallchange.png":False,
    "Kamkar_bigchange.png":False}

Vitelli={
    "Vitelli.png":True,
    "Vitelli small change.png":False,
    "Vitelli big change.png":False}


Mo={
    "Mo.png":True,
    "Mo_smallchange.png":False,
    "Mo_bigchange.png":False}

Ittisak={
    "Ittisak.png":True,
    "Ittisak small change.png":False,
    "Ittisak big change.png":False}

Pendar={
    "Pendar.png":True,
    "Pendar_bigchange.png":False,
    "Pendar_smallchange.png":False}


#using list for schedule 
    #keeps schedule in order
    #loops work better

day_1=[Hamilton,Rose,Pendar,Mo]
day_2=[Vitelli,Ittisak,Kamkar,Mo]
day_3=[Pendar,Rose,Hamilton,Rose]
day_4=[Vitelli,Ittisak,Kamkar,Mo]
day_5=[Hamilton,Vitelli,Pendar,Kamkar]
