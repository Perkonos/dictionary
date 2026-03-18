def change_coords(x1, y1, x2, y2, dict):
    dict["coords"] = [[x1, y1], [x2, y2]]
    dict["wight"] = abs(x1-x2)
    dict["hight"] = abs(y1-y2)
    return dict

rectangle= {"wight" : 6, "height" : 7, "color" : "blue", "coords": [[0, 6], [7, 0]]}

rectangle = change_coords(1, 7, 4, 4, rectangle)
print(rectangle)