rectangle = {"wight" : 10,
             "height" : 6,
             "color" : "red",
             "coords": [[0, 6], [7, 0]]
}
print(rectangle["height"])
print(rectangle["coords"][1])
print(rectangle.get("wight"))
if rectangle.get("area") == None:
    rectangle["area"] = rectangle["wight"] * rectangle["height"]
print(rectangle["area"])