import json

def json_formatting(input_name:str, output_name:str):
    with open(input_name, 'r',encoding='utf-8') as file:
        data = json.load(file)

    with open(output_name, 'w',encoding='utf-8') as file:
        json.dump(data, file, indent=4, ensure_ascii=False)

def output_file(content_list:list, filename:str):
    content_id=0
    for content in content_list:
        with open("Output/{}_{}.json".format(filename,content_id), "w", encoding='utf-8') as file:
            file.writelines(content)
        json_formatting("Output/{}_{}.json".format(filename,content_id),
                        "Output/[F]{}_{}.json".format(filename,content_id))
        content_id+=1