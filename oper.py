from utils import *

def register_student(nm,ag,cr,fs,ps):
    data=read_json()
    if len(data)==0:
        id="1"
    else:
        last_key=list(data.keys())[-1]
        id=str(int(last_key)+1)
    data[id]={
        "name":nm,
        "age":ag,
        "course":cr,
        "fees":fs,
        "address":ps
    }
    write_json(data)
    return "Success"
    

def update_student(id,nm,ag,cr,fs,ps):
    data=read_json()
    if id in data.keys():
        data[id]["name"]=nm
        data[id]["age"]=ag
        data[id]["fees"]=fs
        data[id]["course"]=cr
        data[id]["address"]=ps
        write_json(data)
        return "data updated successfully"
    else:
        return "data not found"

def delete_student(id):
    data=read_json()
    if id in data.keys():
        del data[id]
        write_json(data)
        return "deleted"
    else:
        return "record not found"
        