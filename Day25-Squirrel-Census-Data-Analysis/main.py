import pandas as pd
data = pd.read_csv("2018_Central_Park_Squirrel_Census_-_Squirrel_Data_20261216.csv")
gray_squirrels = (data["Primary Fur Color"] == "Gray").sum()
cinnamon_squirrels = (data["Primary Fur Color"] == "Cinnamon").sum()
black_squirrels =(data["Primary Fur Color"] == "Black").sum()

squirrel_dict = {
    "Fur Color" : ["Gray","Cinnamon","Black"],
    "Count":[gray_squirrels,cinnamon_squirrels,black_squirrels]
}

data = pd.DataFrame(squirrel_dict)
data.to_csv("squirrel_count.csv")
print(data)