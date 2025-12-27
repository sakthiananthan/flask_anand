from json import load, dump


FILE_NAME="data/student.json"

def read_json():
    with open(FILE_NAME) as f:
        data=load(f)
    return data

def write_json(data):
    with open(FILE_NAME,"w") as f:
        dump(data,f,indent=3)
        

# student={
#     "name":"sakthi",
#     "age":"32",
#     "place":"thoothukudi"
# }

# student["course"]="Python"
# print(student)