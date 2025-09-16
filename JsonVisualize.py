import json
def json_visualize(path:str):
    with open(path, 'r',encoding='utf-8') as file:
        data = json.load(file)